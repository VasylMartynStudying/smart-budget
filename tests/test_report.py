import csv
from datetime import date
from pathlib import Path

from PySide6.QtWidgets import QApplication

from app.bll.report_service import ReportService
from app.bll.transaction_service import TransactionService
from app.models.category import Category
from app.models.transaction import Transaction
from app.ui.report_dialog import ReportDialog


def add(service: TransactionService, category: Category, amount: int, text: str = ""):
    assert category.id is not None
    service.add_transaction(Transaction(None, category.id, amount, date.today(), text))


def test_structure_contains_only_expenses(
    report_service: ReportService,
    transaction_service: TransactionService,
    salary: Category,
    food: Category,
) -> None:
    add(transaction_service, salary, 10_000)
    add(transaction_service, food, 300)
    add(transaction_service, food, 200)

    assert report_service.expense_structure() == [("Продукти", 500)]


def test_csv_export(
    report_service: ReportService,
    transaction_service: TransactionService,
    food: Category,
    tmp_path: Path,
) -> None:
    add(transaction_service, food, 123_450, "=1+1; «кава»")
    path = tmp_path / "out.csv"

    assert report_service.export_csv(path) == 1

    assert path.read_bytes().startswith(b"\xef\xbb\xbf")
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.reader(file, delimiter=";"))
    assert rows[1][1:] == ["Витрата", "Продукти", "1234,50", "", "'=1+1; «кава»"]


def test_report_dialog_draws_pie(
    qapp: QApplication,
    report_service: ReportService,
    transaction_service: TransactionService,
    food: Category,
) -> None:
    add(transaction_service, food, 500)

    dialog = ReportDialog(report_service)

    assert len(dialog.chart.series()) == 1
    assert dialog.ui.totalLabel.text() == "Усього: 5,00 грн"
