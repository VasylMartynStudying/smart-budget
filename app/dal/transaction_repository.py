import sqlite3
from dataclasses import replace
from datetime import date

from app.dal.errors import translate_db_errors
from app.models.category import CategoryType
from app.models.transaction import Balance, Transaction, TransactionFilter

_COLUMNS = (
    "id, category_id, amount, created_at, description, "
    "(SELECT group_concat(tag_id) FROM transaction_tags "
    "WHERE transaction_id = transactions.id) AS tag_ids"
)


class TransactionRepository:
    """Приховує SQL-запити до таблиці transactions."""

    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection

    def get_by_id(self, id: int) -> Transaction | None:
        with translate_db_errors():
            row = self._connection.execute(
                f"SELECT {_COLUMNS} FROM transactions WHERE id = ?", (id,)
            ).fetchone()
        return None if row is None else self._row_to_transaction(row)

    def find(self, criteria: TransactionFilter | None = None) -> list[Transaction]:
        where, params = self._build_where(criteria or TransactionFilter())
        with translate_db_errors():
            rows = self._connection.execute(
                f"SELECT {_COLUMNS} FROM transactions{where} "
                "ORDER BY created_at DESC, id DESC",
                params,
            ).fetchall()
        return [self._row_to_transaction(row) for row in rows]

    def totals(self, criteria: TransactionFilter | None = None) -> Balance:
        where, params = self._build_where(criteria or TransactionFilter())
        with translate_db_errors():
            rows = self._connection.execute(
                "SELECT c.type, SUM(t.amount) AS total "
                "FROM (SELECT category_id, amount FROM transactions"
                f"{where}) AS t "
                "JOIN categories c ON c.id = t.category_id GROUP BY c.type",
                params,
            ).fetchall()
        sums = {CategoryType(row["type"]): row["total"] for row in rows}
        return Balance(
            income=sums.get(CategoryType.INCOME, 0),
            expense=sums.get(CategoryType.EXPENSE, 0),
        )

    def add(self, transaction: Transaction) -> Transaction:
        with translate_db_errors(), self._connection:
            cursor = self._connection.execute(
                "INSERT INTO transactions "
                "(category_id, amount, created_at, description) VALUES (?, ?, ?, ?)",
                self._values(transaction),
            )
            self._set_tags(cursor.lastrowid, transaction.tag_ids)
        return replace(transaction, id=cursor.lastrowid)

    def update(self, transaction: Transaction) -> Transaction:
        if transaction.id is None:
            raise ValueError("Transaction id is required for update")

        with translate_db_errors(), self._connection:
            self._connection.execute(
                "UPDATE transactions SET category_id = ?, amount = ?, "
                "created_at = ?, description = ? WHERE id = ?",
                (*self._values(transaction), transaction.id),
            )
            self._set_tags(transaction.id, transaction.tag_ids)
        return transaction

    def delete(self, id: int) -> None:
        with translate_db_errors(), self._connection:
            self._connection.execute("DELETE FROM transactions WHERE id = ?", (id,))

    def _set_tags(self, transaction_id: int, tag_ids: tuple[int, ...]) -> None:
        self._connection.execute(
            "DELETE FROM transaction_tags WHERE transaction_id = ?",
            (transaction_id,),
        )
        self._connection.executemany(
            "INSERT INTO transaction_tags (transaction_id, tag_id) VALUES (?, ?)",
            [(transaction_id, tag_id) for tag_id in tag_ids],
        )

    @staticmethod
    def _build_where(criteria: TransactionFilter) -> tuple[str, list[object]]:
        conditions: list[str] = []
        params: list[object] = []

        def add(condition: str, value: object) -> None:
            conditions.append(condition)
            params.append(value)

        if criteria.date_from is not None:
            add("created_at >= ?", criteria.date_from.isoformat())
        if criteria.date_to is not None:
            add("created_at <= ?", criteria.date_to.isoformat())
        if criteria.amount_min is not None:
            add("amount >= ?", criteria.amount_min)
        if criteria.amount_max is not None:
            add("amount <= ?", criteria.amount_max)
        if criteria.category_id is not None:
            add("category_id = ?", criteria.category_id)
        if criteria.tag_id is not None:
            add(
                "id IN (SELECT transaction_id FROM transaction_tags WHERE tag_id = ?)",
                criteria.tag_id,
            )
        if criteria.text.strip():
            # LIKE у SQLite не ігнорує регістр кирилиці, тому casefold()
            add("instr(casefold(description), ?) > 0", criteria.text.strip().casefold())

        where = f" WHERE {' AND '.join(conditions)}" if conditions else ""
        return where, params

    @staticmethod
    def _values(transaction: Transaction) -> tuple[int, int, str, str]:
        return (
            transaction.category_id,
            transaction.amount,
            transaction.created_at.isoformat(),
            transaction.description,
        )

    @staticmethod
    def _row_to_transaction(row: sqlite3.Row) -> Transaction:
        return Transaction(
            id=row["id"],
            category_id=row["category_id"],
            amount=row["amount"],
            created_at=date.fromisoformat(row["created_at"]),
            description=row["description"],
            tag_ids=tuple(sorted(map(int, row["tag_ids"].split(","))))
            if row["tag_ids"]
            else (),
        )
