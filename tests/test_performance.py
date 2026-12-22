import sqlite3
import time
from datetime import timedelta

from app.bll.anomaly import AnomalyDetector
from app.bll.report_service import ReportService
from app.bll.transaction_service import TransactionService
from app.models.category import Category
from app.models.transaction import Transaction, TransactionFilter
from tests.conftest import TODAY

RECORDS = 12_000
LIMIT_SECONDS = 0.3  # НФВ-1


def test_selection_and_statistics_are_fast(
    connection: sqlite3.Connection,
    transaction_service: TransactionService,
    report_service: ReportService,
    detector: AnomalyDetector,
    food: Category,
) -> None:
    assert food.id is not None
    with connection:
        connection.executemany(
            "INSERT INTO transactions (category_id, amount, created_at) "
            "VALUES (?, ?, ?)",
            [
                (food.id, 100 + i % 900, (TODAY - timedelta(i % 365)).isoformat())
                for i in range(RECORDS)
            ],
        )
    period = TransactionFilter(date_from=TODAY - timedelta(30), category_id=food.id)
    operations = {
        "find all": lambda: transaction_service.find(),
        "find period": lambda: transaction_service.find(period),
        "balance": lambda: transaction_service.get_balance(),
        "structure": lambda: report_service.expense_structure(),
        "anomaly": lambda: detector.check(Transaction(None, food.id, 1_000_000, TODAY)),
    }

    for name, operation in operations.items():
        started = time.perf_counter()
        operation()
        elapsed = time.perf_counter() - started
        assert elapsed < LIMIT_SECONDS, f"{name}: {elapsed:.3f} с"


def test_category_date_query_uses_index(connection: sqlite3.Connection) -> None:
    plan = connection.execute(
        "EXPLAIN QUERY PLAN SELECT * FROM transactions "
        "WHERE category_id = 1 AND created_at >= '2026-01-01'"
    ).fetchall()

    assert "idx_trans_cat_date" in plan[0]["detail"]
