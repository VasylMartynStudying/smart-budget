from PySide6.QtCore import QAbstractTableModel, QModelIndex, QObject, Qt
from PySide6.QtGui import QColor

from app.bll.money import format_amount
from app.models.category import Category, CategoryType
from app.models.tag import Tag
from app.models.transaction import Transaction

HEADERS = ("Дата", "Тип", "Категорія", "Сума, грн", "Мітки", "Опис")
AMOUNT_COLUMN = 3


class TransactionTableModel(QAbstractTableModel):
    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._transactions: list[Transaction] = []
        self._categories: dict[int, Category] = {}
        self._tags: dict[int, str] = {}

    def set_data(
        self,
        transactions: list[Transaction],
        categories: list[Category],
        tags: list[Tag],
    ) -> None:
        self.beginResetModel()
        self._transactions = transactions
        self._categories = {c.id: c for c in categories if c.id is not None}
        self._tags = {t.id: t.name for t in tags if t.id is not None}
        self.endResetModel()

    def transaction_at(self, row: int) -> Transaction:
        return self._transactions[row]

    def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:  # noqa: B008, N802
        return 0 if parent.isValid() else len(self._transactions)

    def columnCount(self, parent: QModelIndex = QModelIndex()) -> int:  # noqa: B008, N802
        return 0 if parent.isValid() else len(HEADERS)

    def headerData(  # noqa: N802
        self,
        section: int,
        orientation: Qt.Orientation,
        role: int = Qt.ItemDataRole.DisplayRole,
    ) -> object:
        if (
            orientation == Qt.Orientation.Horizontal
            and role == Qt.ItemDataRole.DisplayRole
        ):
            return HEADERS[section]
        return None

    def data(self, index: QModelIndex, role: int = Qt.ItemDataRole.DisplayRole):
        if not index.isValid():
            return None
        transaction = self._transactions[index.row()]
        category = self._categories[transaction.category_id]
        is_income = category.type is CategoryType.INCOME

        if role == Qt.ItemDataRole.DisplayRole:
            return (
                transaction.created_at.strftime("%d.%m.%Y"),
                "Дохід" if is_income else "Витрата",
                category.name,
                format_amount(transaction.amount),
                ", ".join(self._tags[i] for i in transaction.tag_ids),
                transaction.description,
            )[index.column()]
        if index.column() == AMOUNT_COLUMN:
            if role == Qt.ItemDataRole.TextAlignmentRole:
                return Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
            if role == Qt.ItemDataRole.ForegroundRole:
                return QColor("#2d6a4f" if is_income else "#c1121f")
        return None
