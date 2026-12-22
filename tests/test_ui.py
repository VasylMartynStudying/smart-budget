from datetime import date

import pytest
from PySide6.QtWidgets import QApplication, QMessageBox

from app.bll.anomaly import AnomalyDetector, StrategySelector
from app.bll.budget_service import BudgetService
from app.bll.category_service import CategoryService
from app.bll.report_service import ReportService
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.models.category import Category
from app.models.transaction import Transaction
from app.ui.category_manager_dialog import CategoryManagerDialog
from app.ui.main_window import MainWindow
from app.ui.transaction_dialog import TransactionDialog


def test_dialog_saves_and_main_window_shows(
    qapp: QApplication,
    category_service: CategoryService,
    transaction_service: TransactionService,
    tag_service: TagService,
    detector: AnomalyDetector,
    budget_service: BudgetService,
    report_service: ReportService,
    strategy_selector: StrategySelector,
    food: Category,
) -> None:
    dialog = TransactionDialog(
        transaction_service, category_service, tag_service, detector
    )
    dialog.ui.amountEdit.setText("120,50")
    dialog.ui.primaryButton.click()

    window = MainWindow(
        category_service,
        transaction_service,
        tag_service,
        detector,
        budget_service,
        report_service,
        strategy_selector,
    )

    assert window._model.rowCount() == 1
    assert window._model.index(0, 3).data() == "120,50"
    assert "-120,50" in window.ui.balanceLabel.text()
    window.ui.searchEdit.setText("нема такого")
    assert window._model.rowCount() == 0


def test_dialog_rejects_bad_amount(
    qapp: QApplication,
    category_service: CategoryService,
    transaction_service: TransactionService,
    tag_service: TagService,
    detector: AnomalyDetector,
    food: Category,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    messages: list[str] = []
    monkeypatch.setattr(QMessageBox, "warning", lambda *args: messages.append(args[2]))
    dialog = TransactionDialog(
        transaction_service, category_service, tag_service, detector
    )
    dialog.ui.amountEdit.setText("-5")
    dialog.ui.primaryButton.click()

    assert messages == ["Сума має бути більшою за нуль"]
    assert transaction_service.find() == []


def test_edit_dialog_loads_values(
    qapp: QApplication,
    category_service: CategoryService,
    transaction_service: TransactionService,
    tag_service: TagService,
    detector: AnomalyDetector,
    salary: Category,
) -> None:
    assert salary.id is not None
    stored = transaction_service.add_transaction(
        Transaction(None, salary.id, 123456, date(2026, 1, 31), "аванс")
    )
    dialog = TransactionDialog(
        transaction_service, category_service, tag_service, detector, stored
    )
    dialog.ui.primaryButton.click()

    assert transaction_service.find() == [stored]


def test_category_dialog_lists_categories(
    qapp: QApplication, category_service: CategoryService, food: Category
) -> None:
    dialog = CategoryManagerDialog(category_service)

    assert dialog.ui.expenseTable.rowCount() == 1
