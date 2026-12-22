import os
import sqlite3
from collections.abc import Generator
from datetime import date

import pytest
from PySide6.QtWidgets import QApplication

from app.bll.anomaly import AnomalyDetector, StrategySelector, ZScoreStrategy
from app.bll.budget_service import BudgetService
from app.bll.category_service import CategoryService
from app.bll.report_service import ReportService
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.dal.budget_repository import BudgetRepository
from app.dal.category_repository import CategoryRepository
from app.dal.settings_repository import SettingsRepository
from app.dal.tag_repository import TagRepository
from app.dal.transaction_repository import TransactionRepository
from app.db.connection import connect, init_schema
from app.models.category import Category, CategoryType

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

TODAY = date(2026, 12, 22)


@pytest.fixture(scope="session")
def qapp() -> QApplication:
    return QApplication.instance() or QApplication([])


@pytest.fixture
def connection() -> Generator[sqlite3.Connection, None, None]:
    db_connection = connect(":memory:")
    init_schema(db_connection)
    yield db_connection
    db_connection.close()


@pytest.fixture
def category_service(connection: sqlite3.Connection) -> CategoryService:
    return CategoryService(CategoryRepository(connection))


@pytest.fixture
def detector(connection: sqlite3.Connection) -> AnomalyDetector:
    return AnomalyDetector(
        TransactionRepository(connection),
        CategoryRepository(connection),
        ZScoreStrategy(),
        today=lambda: TODAY,
    )


@pytest.fixture
def transaction_service(
    connection: sqlite3.Connection, detector: AnomalyDetector
) -> TransactionService:
    return TransactionService(
        TransactionRepository(connection),
        CategoryRepository(connection),
        TagRepository(connection),
        detector,
    )


@pytest.fixture
def salary(category_service: CategoryService) -> Category:
    return category_service.add_category(
        Category(id=None, name="Зарплата", type=CategoryType.INCOME)
    )


@pytest.fixture
def food(category_service: CategoryService) -> Category:
    return category_service.add_category(
        Category(id=None, name="Продукти", type=CategoryType.EXPENSE)
    )


@pytest.fixture
def tag_service(connection: sqlite3.Connection) -> TagService:
    return TagService(TagRepository(connection))


@pytest.fixture
def budget_service(connection: sqlite3.Connection) -> BudgetService:
    return BudgetService(
        BudgetRepository(connection),
        CategoryRepository(connection),
        TransactionRepository(connection),
    )


@pytest.fixture
def report_service(
    connection: sqlite3.Connection,
    transaction_service: TransactionService,
    tag_service: TagService,
) -> ReportService:
    return ReportService(
        transaction_service, CategoryRepository(connection), tag_service
    )


@pytest.fixture
def strategy_selector(
    connection: sqlite3.Connection, detector: AnomalyDetector
) -> StrategySelector:
    return StrategySelector(detector, SettingsRepository(connection))
