from PySide6.QtCore import QDate
from PySide6.QtGui import QAction, QActionGroup
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QFileDialog,
    QHeaderView,
    QMainWindow,
    QMessageBox,
)

from app.bll.anomaly import STRATEGIES, AnomalyDetector, StrategySelector
from app.bll.budget_service import BudgetService
from app.bll.category_service import CategoryService
from app.bll.exceptions import ValidationError
from app.bll.money import format_amount, parse_amount
from app.bll.report_service import ReportService
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.models.category import Category
from app.models.tag import Tag
from app.models.transaction import Transaction, TransactionFilter
from app.ui.budget_dialog import BudgetDialog
from app.ui.category_manager_dialog import CategoryManagerDialog
from app.ui.generated.ui_main_window import Ui_MainWindow
from app.ui.report_dialog import ReportDialog
from app.ui.tag_manager_dialog import TagManagerDialog
from app.ui.transaction_dialog import TransactionDialog
from app.ui.transaction_table_model import TransactionTableModel


class MainWindow(QMainWindow):
    def __init__(
        self,
        category_service: CategoryService,
        transaction_service: TransactionService,
        tag_service: TagService,
        detector: AnomalyDetector,
        budget_service: BudgetService,
        report_service: ReportService,
        strategy_selector: StrategySelector,
    ) -> None:
        super().__init__()
        self._categories = category_service
        self._transactions = transaction_service
        self._tags = tag_service
        self._detector = detector
        self._budgets = budget_service
        self._reports = report_service
        self._strategies = strategy_selector
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self._model = TransactionTableModel(self)
        view = self.ui.transactionsView
        view.setModel(self._model)
        view.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        view.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        view.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        view.setAlternatingRowColors(True)
        view.verticalHeader().setVisible(False)
        header = view.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
        header.setStretchLastSection(True)
        header.setResizeContentsPrecision(100)

        self.ui.categoriesAction.triggered.connect(self._open_categories)
        self.ui.tagsAction.triggered.connect(self._open_tags)
        self.ui.budgetAction.triggered.connect(self._open_budgets)
        self.ui.reportAction.triggered.connect(self._open_report)
        self.ui.exportAction.triggered.connect(self._export_csv)
        self.ui.primaryButton.clicked.connect(self._on_add)
        self.ui.editButton.clicked.connect(self._on_edit)
        self.ui.dangerButton.clicked.connect(self._on_delete)
        self.ui.resetButton.clicked.connect(self._reset_filters)
        view.doubleClicked.connect(self._on_edit)
        view.selectionModel().selectionChanged.connect(self._update_buttons)

        self._fill_algorithm_menu()
        self._connect_filters()
        self._fill_category_filter()
        self._fill_tag_filter()
        self._reset_filters()

    def _fill_algorithm_menu(self) -> None:
        group = QActionGroup(self)  # лише один алгоритм може бути вибраний
        for key, (title, _) in STRATEGIES.items():
            action = self.ui.algorithmMenu.addAction(title)
            action.setData(key)
            action.setCheckable(True)
            action.setChecked(key == self._strategies.current)
            group.addAction(action)
        group.triggered.connect(self._on_algorithm_selected)

    def _on_algorithm_selected(self, action: QAction) -> None:
        self._strategies.select(action.data())
        self.statusBar().showMessage(f"Алгоритм перевірки: {action.text()}")

    def _connect_filters(self) -> None:
        today = QDate.currentDate()
        self.ui.dateFromEdit.setDate(today.addMonths(-1))
        self.ui.dateToEdit.setDate(today)
        for check, edit in (
            (self.ui.dateFromCheck, self.ui.dateFromEdit),
            (self.ui.dateToCheck, self.ui.dateToEdit),
        ):
            check.toggled.connect(edit.setEnabled)
            check.toggled.connect(self.refresh)
            edit.dateChanged.connect(self.refresh)
        for line in (
            self.ui.amountMinEdit,
            self.ui.amountMaxEdit,
            self.ui.searchEdit,
        ):
            line.textChanged.connect(self.refresh)
        self.ui.categoryCombo.currentIndexChanged.connect(self.refresh)
        self.ui.tagCombo.currentIndexChanged.connect(self.refresh)

    def _fill_category_filter(self) -> None:
        self._fill_combo(
            self.ui.categoryCombo, "Усі категорії", self._categories.get_all()
        )

    def _fill_tag_filter(self) -> None:
        self._fill_combo(self.ui.tagCombo, "Усі мітки", self._tags.get_all())

    @staticmethod
    def _fill_combo(
        combo: QComboBox, all_text: str, items: list[Category] | list[Tag]
    ) -> None:
        selected = combo.currentData()
        combo.blockSignals(True)
        combo.clear()
        combo.addItem(all_text, None)
        for entry in items:
            combo.addItem(entry.name, entry.id)
        combo.setCurrentIndex(max(combo.findData(selected), 0))
        combo.blockSignals(False)

    def _read_filter(self) -> TransactionFilter:
        def optional_amount(text: str) -> int | None:
            return parse_amount(text) if text.strip() else None

        ui = self.ui
        return TransactionFilter(
            date_from=ui.dateFromEdit.date().toPython()
            if ui.dateFromCheck.isChecked()
            else None,
            date_to=ui.dateToEdit.date().toPython()
            if ui.dateToCheck.isChecked()
            else None,
            amount_min=optional_amount(ui.amountMinEdit.text()),
            amount_max=optional_amount(ui.amountMaxEdit.text()),
            category_id=ui.categoryCombo.currentData(),
            text=ui.searchEdit.text(),
            tag_id=ui.tagCombo.currentData(),
        )

    def refresh(self) -> None:
        try:
            criteria = self._read_filter()
            transactions = self._transactions.find(criteria)
            balance = self._transactions.get_balance(criteria)
        except ValidationError as exc:
            # Під час набору фільтра не відволікаємо модальними вікнами
            self.statusBar().showMessage(str(exc))
            return
        self.statusBar().showMessage(f"Операцій: {len(transactions)}")
        self._model.set_data(
            transactions, self._categories.get_all(), self._tags.get_all()
        )
        self.ui.balanceLabel.setText(
            f"Доходи: {format_amount(balance.income)}   "
            f"Витрати: {format_amount(balance.expense)}   "
            f"Баланс: {format_amount(balance.total)} грн"
        )
        self._update_buttons()

    def _reset_filters(self) -> None:
        self.ui.dateFromCheck.setChecked(False)
        self.ui.dateToCheck.setChecked(False)
        self.ui.amountMinEdit.clear()
        self.ui.amountMaxEdit.clear()
        self.ui.searchEdit.clear()
        self.ui.categoryCombo.setCurrentIndex(0)
        self.ui.tagCombo.setCurrentIndex(0)
        self.refresh()

    def _selected(self) -> Transaction | None:
        rows = self.ui.transactionsView.selectionModel().selectedRows()
        return self._model.transaction_at(rows[0].row()) if rows else None

    def _update_buttons(self) -> None:
        has_selection = self._selected() is not None
        self.ui.editButton.setEnabled(has_selection)
        self.ui.dangerButton.setEnabled(has_selection)

    def _open_transaction_dialog(self, transaction: Transaction | None) -> None:
        dialog = TransactionDialog(
            self._transactions,
            self._categories,
            self._tags,
            self._detector,
            transaction,
            self,
        )
        if dialog.exec():
            self.refresh()
            self._warn_if_over_budget(dialog.saved)

    def _warn_if_over_budget(self, transaction: Transaction | None) -> None:
        if transaction is None:
            return
        status = self._budgets.check_exceeded(transaction)
        if status is None or status.limit is None:
            return
        QMessageBox.warning(
            self,
            "Ліміт перевищено",
            f"Витрати в категорії «{status.category.name}» за "
            f"{transaction.created_at:%m.%Y}: {format_amount(status.spent)} грн "
            f"при ліміті {format_amount(status.limit)} грн.",
        )

    def _on_add(self) -> None:
        self._open_transaction_dialog(None)

    def _on_edit(self) -> None:
        transaction = self._selected()
        if transaction is not None:
            self._open_transaction_dialog(transaction)

    def _on_delete(self) -> None:
        transaction = self._selected()
        if transaction is None or transaction.id is None:
            return
        answer = QMessageBox.question(
            self, "Видалення операції", "Видалити вибрану операцію?"
        )
        if answer == QMessageBox.StandardButton.Yes:
            self._transactions.delete_transaction(transaction.id)
            self.refresh()

    def _open_categories(self) -> None:
        CategoryManagerDialog(self._categories, self).exec()
        self._fill_category_filter()
        self.refresh()

    def _open_tags(self) -> None:
        TagManagerDialog(self._tags, self).exec()
        self._fill_tag_filter()
        self.refresh()

    def _open_budgets(self) -> None:
        BudgetDialog(self._budgets, self).exec()

    def _open_report(self) -> None:
        ReportDialog(self._reports, self).exec()

    def _export_csv(self) -> None:
        try:
            criteria = self._read_filter()
        except ValidationError as exc:
            QMessageBox.warning(self, "Помилка введення", str(exc))
            return
        path, _ = QFileDialog.getSaveFileName(
            self, "Експорт у CSV", "transactions.csv", "CSV (*.csv)"
        )
        if not path:
            return
        try:
            count = self._reports.export_csv(path, criteria)
        except (OSError, ValidationError) as exc:
            QMessageBox.warning(self, "Помилка експорту", str(exc))
            return
        self.statusBar().showMessage(f"Експортовано операцій: {count}")
