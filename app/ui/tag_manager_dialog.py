from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QListWidgetItem, QMessageBox, QWidget

from app.bll.exceptions import ValidationError
from app.bll.tag_service import TagService
from app.ui.generated.ui_tag_manager_dialog import Ui_TagManagerDialog


class TagManagerDialog(QDialog):
    def __init__(self, service: TagService, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._service = service
        self.ui = Ui_TagManagerDialog()
        self.ui.setupUi(self)

        self.ui.nameEdit.returnPressed.connect(self._on_add)
        self.ui.primaryButton.clicked.connect(self._on_add)
        self.ui.editButton.clicked.connect(self._on_rename)
        self.ui.dangerButton.clicked.connect(self._on_delete)
        self.ui.tagList.itemSelectionChanged.connect(self._on_selection_changed)
        self._reload()

    def _reload(self) -> None:
        self.ui.tagList.clear()
        for tag in self._service.get_all():
            item = QListWidgetItem(tag.name, self.ui.tagList)
            item.setData(Qt.ItemDataRole.UserRole, tag.id)
        self._on_selection_changed()

    def _selected(self) -> QListWidgetItem | None:
        items = self.ui.tagList.selectedItems()
        return items[0] if items else None

    def _on_selection_changed(self) -> None:
        item = self._selected()
        self.ui.editButton.setEnabled(item is not None)
        self.ui.dangerButton.setEnabled(item is not None)
        if item is not None:
            self.ui.nameEdit.setText(item.text())

    def _on_add(self) -> None:
        try:
            self._service.add_tag(self.ui.nameEdit.text())
        except ValidationError as exc:
            QMessageBox.warning(self, "Помилка", str(exc))
            return
        self.ui.nameEdit.clear()
        self._reload()

    def _on_rename(self) -> None:
        item = self._selected()
        if item is None:
            return
        try:
            self._service.rename_tag(
                item.data(Qt.ItemDataRole.UserRole), self.ui.nameEdit.text()
            )
        except ValidationError as exc:
            QMessageBox.warning(self, "Помилка", str(exc))
            return
        self._reload()

    def _on_delete(self) -> None:
        item = self._selected()
        if item is None:
            return
        answer = QMessageBox.question(
            self,
            "Видалення мітки",
            "Видалити мітку? Операції залишаться, але без неї.",
        )
        if answer == QMessageBox.StandardButton.Yes:
            self._service.delete_tag(item.data(Qt.ItemDataRole.UserRole))
            self.ui.nameEdit.clear()
            self._reload()
