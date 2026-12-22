import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager


class DataAccessError(Exception):
    """Помилка роботи зі сховищем даних."""


class IntegrityViolationError(DataAccessError):
    """Порушено обмеження цілісності БД."""


@contextmanager
def translate_db_errors() -> Iterator[None]:
    """Не випускає винятки sqlite3 за межі шару доступу до даних."""
    try:
        yield
    except sqlite3.IntegrityError as exc:
        raise IntegrityViolationError(f"Порушення цілісності даних: {exc}") from exc
    except sqlite3.Error as exc:
        raise DataAccessError(f"Помилка бази даних: {exc}") from exc
