import sys

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMessageBox

from app.bll.anomaly import AnomalyDetector, StrategySelector, ZScoreStrategy
from app.bll.budget_service import BudgetService
from app.bll.category_service import CategoryService
from app.bll.report_service import ReportService
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.dal.budget_repository import BudgetRepository
from app.dal.category_repository import CategoryRepository
from app.dal.errors import DataAccessError
from app.dal.settings_repository import SettingsRepository
from app.dal.tag_repository import TagRepository
from app.dal.transaction_repository import TransactionRepository
from app.db.connection import connect, default_db_path, init_schema
from app.ui.error_handler import install_error_handler
from app.ui.main_window import MainWindow
from app.ui.theme import load_stylesheet


def main() -> None:
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(load_stylesheet())
    install_error_handler()
    try:
        connection = connect(default_db_path())
        init_schema(connection)
    except (DataAccessError, OSError) as exc:
        QMessageBox.critical(
            None,
            "Помилка",
            f"Не вдалося відкрити базу даних {default_db_path()}\n\n{exc}",
        )
        sys.exit(1)
    categories = CategoryRepository(connection)
    tags = TagRepository(connection)
    transactions = TransactionRepository(connection)
    detector = AnomalyDetector(transactions, categories, ZScoreStrategy())
    # Застосовує збережений користувачем алгоритм
    strategy_selector = StrategySelector(detector, SettingsRepository(connection))
    tag_service = TagService(tags)
    transaction_service = TransactionService(transactions, categories, tags, detector)
    window = MainWindow(
        CategoryService(categories),
        transaction_service,
        tag_service,
        detector,
        BudgetService(BudgetRepository(connection), categories, transactions),
        ReportService(transaction_service, categories, tag_service),
        strategy_selector,
    )
    window.show()
    if "--smoke-test" in sys.argv:  # перевірка зібраного файлу: запуск і вихід
        QTimer.singleShot(0, app.quit)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
