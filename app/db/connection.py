import sqlite3
import sys
from pathlib import Path

from app.dal.errors import translate_db_errors

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    type TEXT NOT NULL CHECK(type IN ('INCOME', 'EXPENSE'))
);

CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_id INTEGER NOT NULL REFERENCES categories(id) ON DELETE RESTRICT,
    amount INTEGER NOT NULL CHECK(amount > 0),
    created_at TEXT NOT NULL CHECK(created_at <> ''),
    description TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS tags (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS transaction_tags (
    transaction_id INTEGER NOT NULL
        REFERENCES transactions(id) ON DELETE CASCADE,
    tag_id INTEGER NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
    PRIMARY KEY (transaction_id, tag_id)
);

CREATE TABLE IF NOT EXISTS budgets (
    category_id INTEGER PRIMARY KEY
        REFERENCES categories(id) ON DELETE CASCADE,
    limit_amount INTEGER NOT NULL CHECK(limit_amount > 0)
);

CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_trans_cat_date
    ON transactions(category_id, created_at);
CREATE INDEX IF NOT EXISTS idx_trans_date ON transactions(created_at);
"""


def application_root() -> Path:
    """
    Writable app directory in source tree and after PyInstaller freeze.

    PyInstaller's ``sys._MEIPASS`` is a temporary extract dir (especially in
    onefile mode), so a persistent SQLite file must live next to the exe.
    """

    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parents[2]


def default_db_path() -> Path:
    return application_root() / "data" / "smart_budget.db"


def connect(db_path: str | Path = ":memory:") -> sqlite3.Connection:
    if db_path != ":memory:":
        path = Path(db_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        db_path = path

    with translate_db_errors():
        connection = sqlite3.connect(db_path)
        connection.row_factory = sqlite3.Row
        connection.execute("PRAGMA foreign_keys = ON")
        connection.create_function("casefold", 1, str.casefold, deterministic=True)
    return connection


def init_schema(connection: sqlite3.Connection) -> None:
    with translate_db_errors():
        connection.executescript(SCHEMA_SQL)
        connection.commit()
