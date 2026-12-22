import sqlite3

from app.dal.errors import translate_db_errors


class BudgetRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection

    def get_limits(self) -> dict[int, int]:
        with translate_db_errors():
            rows = self._connection.execute(
                "SELECT category_id, limit_amount FROM budgets"
            ).fetchall()
        return {row["category_id"]: row["limit_amount"] for row in rows}

    def set_limit(self, category_id: int, amount: int) -> None:
        with translate_db_errors(), self._connection:
            self._connection.execute(
                "INSERT INTO budgets (category_id, limit_amount) VALUES (?, ?) "
                "ON CONFLICT(category_id) DO UPDATE "
                "SET limit_amount = excluded.limit_amount",
                (category_id, amount),
            )

    def delete_limit(self, category_id: int) -> None:
        with translate_db_errors(), self._connection:
            self._connection.execute(
                "DELETE FROM budgets WHERE category_id = ?", (category_id,)
            )
