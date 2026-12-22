from datetime import date

import pytest
from PySide6.QtWidgets import QApplication

from app.bll.budget_service import BudgetService
from app.bll.exceptions import ValidationError
from app.bll.transaction_service import TransactionService
from app.models.category import Category
from app.models.transaction import Transaction
from app.ui.budget_dialog import BudgetDialog


def test_limit_counts_only_its_month(
    budget_service: BudgetService,
    transaction_service: TransactionService,
    food: Category,
) -> None:
    assert food.id is not None
    budget_service.set_limit(food.id, 1_000)
    transaction_service.add_transaction(
        Transaction(None, food.id, 900, date(2026, 11, 30))
    )
    inside = transaction_service.add_transaction(
        Transaction(None, food.id, 1_000, date(2026, 12, 31))
    )
    assert budget_service.check_exceeded(inside) is None

    over = transaction_service.add_transaction(
        Transaction(None, food.id, 1, date(2026, 12, 1))
    )
    status = budget_service.check_exceeded(over)

    assert status is not None
    assert (status.spent, status.limit) == (1_001, 1_000)


def test_income_category_has_no_budget(
    budget_service: BudgetService, salary: Category
) -> None:
    assert salary.id is not None
    with pytest.raises(ValidationError):
        budget_service.set_limit(salary.id, 100)


def test_dialog_sets_and_removes_limit(
    qapp: QApplication, budget_service: BudgetService, food: Category
) -> None:
    dialog = BudgetDialog(budget_service)
    dialog.ui.budgetTable.selectRow(0)
    dialog.ui.limitEdit.setText("500")
    dialog.ui.primaryButton.click()
    assert dialog.ui.budgetTable.item(0, 2).text() == "500,00"

    dialog.ui.dangerButton.click()
    assert dialog.ui.budgetTable.item(0, 2).text() == "—"
