import sys
import traceback
from types import TracebackType

from PySide6.QtWidgets import QMessageBox

from app.dal.errors import DataAccessError


def show_unhandled_error(
    exc_type: type[BaseException],
    exc: BaseException,
    tb: TracebackType | None,
) -> None:
    """Замість аварійного завершення показує користувачу повідомлення."""
    traceback.print_exception(exc_type, exc, tb)
    message = (
        str(exc) if isinstance(exc, DataAccessError) else f"Несподівана помилка: {exc}"
    )
    QMessageBox.critical(None, "Помилка", message)


def install_error_handler() -> None:
    sys.excepthook = show_unhandled_error
