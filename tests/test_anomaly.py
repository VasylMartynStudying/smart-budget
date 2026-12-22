import random
import sqlite3
import statistics
from datetime import date, timedelta

import pytest
from PySide6.QtWidgets import QApplication, QMessageBox

from app.bll.anomaly import (
    AnomalyDetector,
    IQRStrategy,
    RunningStats,
    StrategySelector,
    ZScoreStrategy,
)
from app.bll.budget_service import BudgetService
from app.bll.category_service import CategoryService
from app.bll.report_service import ReportService
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.dal.settings_repository import SettingsRepository
from app.models.category import Category
from app.models.transaction import Transaction
from app.ui.main_window import MainWindow
from app.ui.transaction_dialog import TransactionDialog
from tests.conftest import TODAY

HISTORY = [10_000, 11_000, 9_000, 10_500, 9_500]


def expense(category: Category, amount: int, days_ago: int = 1) -> Transaction:
    assert category.id is not None
    return Transaction(None, category.id, amount, TODAY - timedelta(days=days_ago))


def fill(service: TransactionService, category: Category) -> list[Transaction]:
    return [service.add_transaction(expense(category, a)) for a in HISTORY]


def test_z_score_for_known_array() -> None:
    values = [2, 4, 4, 4, 5, 5, 7, 9]
    stats = RunningStats()
    for value in values:
        stats.add(value)

    z = ZScoreStrategy.score(9, stats.mean, stats.std)

    assert z == pytest.approx((9 - 5) / statistics.stdev(values))


def test_incremental_add_and_remove_match_full_recalculation() -> None:
    generator = random.Random(1)
    stats = RunningStats()
    values: list[int] = []
    for _ in range(500):
        if len(values) > 2 and generator.random() < 0.4:
            stats.remove(values.pop(generator.randrange(len(values))))
        else:
            values.append(generator.randint(1, 1_000_000))
            stats.add(values[-1])
        if len(values) > 1:
            assert stats.mean == pytest.approx(statistics.mean(values))
            assert stats.std == pytest.approx(statistics.stdev(values))


@pytest.mark.parametrize("strategy", [ZScoreStrategy(), IQRStrategy()])
def test_strategies_flag_only_outliers(strategy) -> None:
    stats = RunningStats()
    for value in HISTORY:
        stats.add(value)

    assert strategy.check(10_200, stats, HISTORY) is None
    high = strategy.check(100_000, stats, HISTORY)
    assert high is not None and high.is_higher
    low = strategy.check(100, stats, HISTORY)
    assert low is not None and not low.is_higher


def test_detector_needs_enough_history(
    detector: AnomalyDetector,
    transaction_service: TransactionService,
    food: Category,
) -> None:
    for amount in HISTORY[:4]:
        transaction_service.add_transaction(expense(food, amount))

    assert detector.check(expense(food, 1_000_000)) is None


def test_detector_ignores_income_and_old_records(
    detector: AnomalyDetector,
    transaction_service: TransactionService,
    salary: Category,
    food: Category,
) -> None:
    fill(transaction_service, salary)
    for amount in HISTORY:
        transaction_service.add_transaction(expense(food, amount, days_ago=90))

    assert detector.check(expense(salary, 1_000_000)) is None
    assert detector.check(expense(food, 1_000_000)) is None


def test_detector_cache_follows_changes(
    detector: AnomalyDetector,
    transaction_service: TransactionService,
    food: Category,
) -> None:
    assert detector.check(expense(food, 1)) is None  # кеш створено порожнім
    stored = fill(transaction_service, food)
    anomaly = detector.check(expense(food, 100_000))
    assert anomaly is not None
    assert anomaly.typical == pytest.approx(statistics.mean(HISTORY))

    assert stored[0].id is not None
    transaction_service.delete_transaction(stored[0].id)
    assert detector.check(expense(food, 100_000)) is None  # лишилось 4 записи


def test_edited_transaction_is_excluded(
    detector: AnomalyDetector,
    transaction_service: TransactionService,
    food: Category,
) -> None:
    stored = fill(transaction_service, food)
    stored[0].amount = 100_000

    # без самої операції лишається 4 записи, чого замало
    assert detector.check(stored[0]) is None


def test_window_moves_with_date(
    transaction_service: TransactionService,
    detector: AnomalyDetector,
    food: Category,
) -> None:
    fill(transaction_service, food)
    assert detector.check(expense(food, 100_000)) is not None

    detector._today = lambda: date(2027, 6, 1)

    assert detector.check(expense(food, 100_000)) is None


@pytest.mark.parametrize(
    ("answer", "saved"),
    [(QMessageBox.StandardButton.No, 5), (QMessageBox.StandardButton.Yes, 6)],
)
def test_dialog_asks_confirmation(
    qapp: QApplication,
    category_service: CategoryService,
    transaction_service: TransactionService,
    tag_service: TagService,
    detector: AnomalyDetector,
    food: Category,
    monkeypatch: pytest.MonkeyPatch,
    answer: QMessageBox.StandardButton,
    saved: int,
) -> None:
    fill(transaction_service, food)
    asked: list[str] = []
    monkeypatch.setattr(
        QMessageBox, "question", lambda *args: asked.append(args[2]) or answer
    )
    dialog = TransactionDialog(
        transaction_service, category_service, tag_service, detector
    )
    dialog.ui.amountEdit.setText("5000")
    dialog.ui.dateEdit.setDate(TODAY)
    dialog.ui.primaryButton.click()

    assert "~100,00 грн" in asked[0]
    assert dialog.ui.amountEdit.styleSheet()
    assert len(transaction_service.find()) == saved


def test_switching_changes_result_and_is_remembered(
    connection: sqlite3.Connection,
    detector: AnomalyDetector,
    strategy_selector: StrategySelector,
    transaction_service: TransactionService,
    food: Category,
) -> None:
    fill(transaction_service, food)
    transaction_service.add_transaction(expense(food, 100_000))  # разова покупка
    candidate = expense(food, 50_000)
    assert detector.check(candidate) is None  # Z-score

    strategy_selector.select("iqr")

    assert detector.check(candidate) is not None
    restored = StrategySelector(detector, SettingsRepository(connection))
    assert restored.current == "iqr"


def test_menu_selects_algorithm(
    qapp: QApplication,
    category_service: CategoryService,
    transaction_service: TransactionService,
    tag_service: TagService,
    detector: AnomalyDetector,
    budget_service: BudgetService,
    report_service: ReportService,
    strategy_selector: StrategySelector,
) -> None:
    window = MainWindow(
        category_service,
        transaction_service,
        tag_service,
        detector,
        budget_service,
        report_service,
        strategy_selector,
    )
    zscore, iqr = window.ui.algorithmMenu.actions()
    assert zscore.isChecked()

    iqr.trigger()

    assert strategy_selector.current == "iqr"
    assert iqr.isChecked() and not zscore.isChecked()
