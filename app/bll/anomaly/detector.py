from collections.abc import Callable
from dataclasses import dataclass, field, replace
from datetime import date, timedelta

from app.bll.anomaly.stats import RunningStats
from app.bll.anomaly.strategies import Anomaly, IAnomalyStrategy
from app.dal.category_repository import CategoryRepository
from app.dal.transaction_repository import TransactionRepository
from app.models.category import CategoryType
from app.models.transaction import Transaction, TransactionFilter


@dataclass
class _Window:
    stats: RunningStats = field(default_factory=RunningStats)
    values: dict[int, int] = field(default_factory=dict)  # id -> сума

    def add(self, transaction_id: int, amount: int) -> None:
        self.values[transaction_id] = amount
        self.stats.add(amount)

    def remove(self, transaction_id: int) -> None:
        amount = self.values.pop(transaction_id, None)
        if amount is not None:
            self.stats.remove(amount)


class AnomalyDetector:
    """Перевіряє витрату за історією категорії за останні window_days днів.

    Статистика кешується в пам'яті: категорія зчитується з БД один раз,
    далі оновлюється інкрементально. Зі зміною доби вікно зсувається,
    тому кеш будується заново.
    """

    def __init__(
        self,
        transactions: TransactionRepository,
        categories: CategoryRepository,
        strategy: IAnomalyStrategy,
        window_days: int = 90,
        min_samples: int = 5,
        today: Callable[[], date] = date.today,
    ) -> None:
        self._transactions = transactions
        self._categories = categories
        self._strategy = strategy
        self._window_days = window_days
        self._min_samples = min_samples
        self._today = today
        self._cache: dict[int, _Window] = {}
        self._cache_date: date | None = None

    def set_strategy(self, strategy: IAnomalyStrategy) -> None:
        """Кеш статистики лишається: він потрібен обом алгоритмам."""
        self._strategy = strategy

    def check(self, transaction: Transaction) -> Anomaly | None:
        category = self._categories.get_by_id(transaction.category_id)
        if category is None or category.type is not CategoryType.EXPENSE:
            return None

        window = self._window(transaction.category_id)
        own = window.values.get(transaction.id) if transaction.id else None
        stats, values = window.stats, window.values
        if own is not None:  # редагована операція не порівнюється сама з собою
            stats = replace(stats)
            stats.remove(own)
            values = {k: v for k, v in values.items() if k != transaction.id}
        if stats.count < self._min_samples:
            return None
        return self._strategy.check(transaction.amount, stats, values.values())

    def on_added(self, transaction: Transaction) -> None:
        window = self._cache.get(transaction.category_id)
        if window is not None and self._in_window(transaction.created_at):
            assert transaction.id is not None
            window.add(transaction.id, transaction.amount)

    def on_removed(self, transaction: Transaction) -> None:
        window = self._cache.get(transaction.category_id)
        if window is not None and transaction.id is not None:
            window.remove(transaction.id)

    def _start(self) -> date:
        return self._today() - timedelta(days=self._window_days - 1)

    def _in_window(self, day: date) -> bool:
        return self._start() <= day <= self._today()

    def _window(self, category_id: int) -> _Window:
        if self._cache_date != self._today():
            self._cache.clear()
            self._cache_date = self._today()
        window = self._cache.get(category_id)
        if window is None:
            window = _Window()
            criteria = TransactionFilter(
                date_from=self._start(),
                date_to=self._today(),
                category_id=category_id,
            )
            for item in self._transactions.find(criteria):
                assert item.id is not None
                window.add(item.id, item.amount)
            self._cache[category_id] = window
        return window
