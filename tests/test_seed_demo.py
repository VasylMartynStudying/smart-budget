import sqlite3
from datetime import date

import pytest
from scripts.seed_demo import COMPARISON_CATEGORY, is_empty, seed

from app.bll.anomaly import AnomalyDetector, IQRStrategy
from app.bll.budget_service import BudgetService
from app.models.transaction import Transaction
from tests.conftest import TODAY


def category_id(connection: sqlite3.Connection, name: str) -> int:
    return connection.execute(
        "SELECT id FROM categories WHERE name = ?", (name,)
    ).fetchone()["id"]


def test_demo_data_supports_the_demonstration(
    connection: sqlite3.Connection,
    detector: AnomalyDetector,
    budget_service: BudgetService,
) -> None:
    assert seed(connection, TODAY) > 100
    assert not is_empty(connection)

    coffee = Transaction(
        None, category_id(connection, COMPARISON_CATEGORY), 500_00, TODAY
    )
    assert detector.check(coffee) is None  # Z-score
    detector.set_strategy(IQRStrategy())
    assert detector.check(coffee) is not None

    assert any(s.exceeded for s in budget_service.get_statuses(TODAY))


@pytest.mark.parametrize("today", [date(2027, 1, 1), date(2027, 3, 31)])
def test_demo_data_works_on_any_date(
    connection: sqlite3.Connection, budget_service: BudgetService, today: date
) -> None:
    seed(connection, today)

    assert any(s.exceeded for s in budget_service.get_statuses(today))
