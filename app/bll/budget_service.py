import calendar
from datetime import date

from app.bll.exceptions import ValidationError
from app.dal.budget_repository import BudgetRepository
from app.dal.category_repository import CategoryRepository
from app.dal.transaction_repository import TransactionRepository
from app.models.budget import BudgetStatus
from app.models.category import Category, CategoryType
from app.models.transaction import Transaction, TransactionFilter


class BudgetService:
    """Щомісячні ліміти витрат. Ліміт категорії діє для кожного місяця."""

    def __init__(
        self,
        budgets: BudgetRepository,
        categories: CategoryRepository,
        transactions: TransactionRepository,
    ) -> None:
        self._budgets = budgets
        self._categories = categories
        self._transactions = transactions

    def set_limit(self, category_id: int, amount: int) -> None:
        category = self._categories.get_by_id(category_id)
        if category is None or category.type is not CategoryType.EXPENSE:
            raise ValidationError("Ліміт можна задати лише для категорії витрат")
        if amount <= 0:
            raise ValidationError("Ліміт має бути більшим за нуль")
        self._budgets.set_limit(category_id, amount)

    def remove_limit(self, category_id: int) -> None:
        self._budgets.delete_limit(category_id)

    def get_statuses(self, month: date) -> list[BudgetStatus]:
        limits = self._budgets.get_limits()
        return [
            self._status(category, limits, month)
            for category in self._categories.get_all()
            if category.type is CategoryType.EXPENSE
        ]

    def check_exceeded(self, transaction: Transaction) -> BudgetStatus | None:
        """Статус, якщо ліміт у місяці операції перевищено."""
        category = self._categories.get_by_id(transaction.category_id)
        if category is None or category.type is not CategoryType.EXPENSE:
            return None
        status = self._status(
            category, self._budgets.get_limits(), transaction.created_at
        )
        return status if status.exceeded else None

    def _status(
        self, category: Category, limits: dict[int, int], month: date
    ) -> BudgetStatus:
        assert category.id is not None
        last_day = calendar.monthrange(month.year, month.month)[1]
        criteria = TransactionFilter(
            date_from=month.replace(day=1),
            date_to=month.replace(day=last_day),
            category_id=category.id,
        )
        return BudgetStatus(
            category=category,
            limit=limits.get(category.id),
            spent=self._transactions.totals(criteria).expense,
        )
