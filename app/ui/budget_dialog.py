from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QDialog,
    QHeaderView,
    QMessageBox,
    QProgressBar,
    QTableWidgetItem,
    QWidget,
)

from app.bll.budget_service import BudgetService
from app.bll.exceptions import ValidationError
from app.bll.money import format_amount, parse_amount
from app.ui.generated.ui_budget_dialog import Ui_BudgetDialog

HEADERS = ["Категорія", "Витрачено, грн", "Ліміт, грн", "Виконання"]


class BudgetDialog(QDialog):
    def __init__(self, service: BudgetService, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._service = service
        self.ui = Ui_BudgetDialog()
        self.ui.setupUi(self)

        table = self.ui.budgetTable
        table.setColumnCount(len(HEADERS))
        table.setHorizontalHeaderLabels(HEADERS)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        table.verticalHeader().setVisible(False)
        table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        self.ui.monthEdit.setDate(QDate.currentDate())
        self.ui.monthEdit.dateChanged.connect(self._reload)
        table.itemSelectionChanged.connect(self._on_selection_changed)
        self.ui.primaryButton.clicked.connect(self._on_set)
        self.ui.dangerButton.clicked.connect(self._on_remove)
        self.ui.limitEdit.returnPressed.connect(self._on_set)
        self._reload()

    def _reload(self) -> None:
        selected = self._selected_id()
        statuses = self._service.get_statuses(self.ui.monthEdit.date().toPython())
        table = self.ui.budgetTable
        table.clearContents()
        table.setRowCount(len(statuses))
        for row, status in enumerate(statuses):
            name = QTableWidgetItem(status.category.name)
            name.setData(Qt.ItemDataRole.UserRole, status.category.id)
            table.setItem(row, 0, name)
            table.setItem(row, 1, QTableWidgetItem(format_amount(status.spent)))
            limit = "—" if status.limit is None else format_amount(status.limit)
            table.setItem(row, 2, QTableWidgetItem(limit))
            if status.limit is not None:
                percent = status.spent * 100 // status.limit
                bar = QProgressBar()
                bar.setValue(min(percent, 100))
                bar.setFormat(f"{percent}%")
                if status.exceeded:
                    bar.setStyleSheet(
                        "QProgressBar::chunk { background-color: #e5383b; }"
                    )
                table.setCellWidget(row, 3, bar)
            if status.category.id == selected:
                table.selectRow(row)
        self._on_selection_changed()

    def _selected_id(self) -> int | None:
        items = self.ui.budgetTable.selectedItems()
        if not items:
            return None
        row = items[0].row()
        return self.ui.budgetTable.item(row, 0).data(Qt.ItemDataRole.UserRole)

    def _on_selection_changed(self) -> None:
        has_selection = self._selected_id() is not None
        self.ui.primaryButton.setEnabled(has_selection)
        self.ui.dangerButton.setEnabled(has_selection)

    def _on_set(self) -> None:
        category_id = self._selected_id()
        if category_id is None:
            return
        try:
            self._service.set_limit(category_id, parse_amount(self.ui.limitEdit.text()))
        except ValidationError as exc:
            QMessageBox.warning(self, "Помилка введення", str(exc))
            return
        self.ui.limitEdit.clear()
        self._reload()

    def _on_remove(self) -> None:
        category_id = self._selected_id()
        if category_id is not None:
            self._service.remove_limit(category_id)
            self._reload()
