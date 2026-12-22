from datetime import date

from PySide6.QtCore import QDate, Qt
from PySide6.QtWidgets import QDialog, QListWidgetItem, QMessageBox, QWidget

from app.bll.anomaly import AnomalyDetector
from app.bll.category_service import CategoryService
from app.bll.exceptions import ValidationError
from app.bll.money import format_amount, parse_amount
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.models.category import CategoryType
from app.models.transaction import Transaction
from app.ui.generated.ui_transaction_dialog import Ui_TransactionDialog

HIGHLIGHT = "border: 2px solid #e09f3e; background-color: #fff3d6;"


class TransactionDialog(QDialog):
    """Додавання нової або редагування наявної операції."""

    def __init__(
        self,
        transactions: TransactionService,
        categories: CategoryService,
        tags: TagService,
        detector: AnomalyDetector,
        transaction: Transaction | None = None,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._transactions = transactions
        self._categories = categories
        self._detector = detector
        self._transaction = transaction
        self.saved: Transaction | None = None
        self.ui = Ui_TransactionDialog()
        self.ui.setupUi(self)

        self.ui.typeCombo.addItem("Витрата", CategoryType.EXPENSE.value)
        self.ui.typeCombo.addItem("Дохід", CategoryType.INCOME.value)
        self.ui.typeCombo.currentIndexChanged.connect(self._fill_categories)
        self.ui.primaryButton.clicked.connect(self._on_save)
        self.ui.cancelButton.clicked.connect(self.reject)
        self._fill_categories()
        for tag in tags.get_all():
            item = QListWidgetItem(tag.name, self.ui.tagList)
            item.setData(Qt.ItemDataRole.UserRole, tag.id)
            item.setCheckState(Qt.CheckState.Unchecked)

        if transaction is None:
            self.setWindowTitle("Нова операція")
            self.ui.dateEdit.setDate(QDate.currentDate())
        else:
            self.setWindowTitle("Редагування операції")
            self._load(transaction)

    def _fill_categories(self) -> None:
        category_type = CategoryType(self.ui.typeCombo.currentData())
        self.ui.categoryCombo.clear()
        for category in self._categories.get_all(category_type):
            self.ui.categoryCombo.addItem(category.name, category.id)

    def _tag_items(self) -> list[QListWidgetItem]:
        return [self.ui.tagList.item(i) for i in range(self.ui.tagList.count())]

    def _load(self, transaction: Transaction) -> None:
        category = self._categories.get_by_id(transaction.category_id)
        if category is not None:
            type_index = self.ui.typeCombo.findData(category.type.value)
            self.ui.typeCombo.setCurrentIndex(type_index)
        self.ui.categoryCombo.setCurrentIndex(
            self.ui.categoryCombo.findData(transaction.category_id)
        )
        self.ui.amountEdit.setText(format_amount(transaction.amount))
        value = transaction.created_at
        self.ui.dateEdit.setDate(QDate(value.year, value.month, value.day))
        self.ui.descriptionEdit.setText(transaction.description)
        for item in self._tag_items():
            if item.data(Qt.ItemDataRole.UserRole) in transaction.tag_ids:
                item.setCheckState(Qt.CheckState.Checked)

    def _read_form(self) -> Transaction:
        category_id = self.ui.categoryCombo.currentData()
        if category_id is None:
            raise ValidationError("Оберіть категорію (спочатку створіть її в меню)")
        value: date = self.ui.dateEdit.date().toPython()
        return Transaction(
            id=None if self._transaction is None else self._transaction.id,
            category_id=category_id,
            amount=parse_amount(self.ui.amountEdit.text()),
            created_at=value,
            description=self.ui.descriptionEdit.text(),
            tag_ids=tuple(
                item.data(Qt.ItemDataRole.UserRole)
                for item in self._tag_items()
                if item.checkState() == Qt.CheckState.Checked
            ),
        )

    def _on_save(self) -> None:
        try:
            transaction = self._transactions.validate(self._read_form())
            if not self._confirm_anomaly(transaction):
                return
            if transaction.id is None:
                self.saved = self._transactions.add_transaction(transaction)
            else:
                self.saved = self._transactions.update_transaction(transaction)
        except ValidationError as exc:
            QMessageBox.warning(self, "Помилка введення", str(exc))
            return
        self.accept()

    def _confirm_anomaly(self, transaction: Transaction) -> bool:
        """True, якщо сума звичайна або користувач підтвердив її."""
        old = self._transaction
        if old is not None and (old.amount, old.category_id, old.created_at) == (
            transaction.amount,
            transaction.category_id,
            transaction.created_at,
        ):
            return True
        anomaly = self._detector.check(transaction)
        self.ui.amountEdit.setStyleSheet(HIGHLIGHT if anomaly else "")
        if anomaly is None:
            return True
        comparison = "перевищує ваші" if anomaly.is_higher else "менша за ваші"
        answer = QMessageBox.question(
            self,
            "Незвична сума",
            f"Сума суттєво {comparison} звичайні витрати в цій категорії "
            f"(~{format_amount(round(anomaly.typical))} грн). "
            "Ви впевнені, що вказали суму правильно?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return answer == QMessageBox.StandardButton.Yes
