import sqlite3

from app.dal.errors import translate_db_errors
from app.models.tag import Tag


class TagRepository:
    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection

    def get_all(self) -> list[Tag]:
        with translate_db_errors():
            rows = self._connection.execute(
                "SELECT id, name FROM tags ORDER BY name"
            ).fetchall()
        return [Tag(row["id"], row["name"]) for row in rows]

    def add(self, tag: Tag) -> Tag:
        with translate_db_errors(), self._connection:
            cursor = self._connection.execute(
                "INSERT INTO tags (name) VALUES (?)", (tag.name,)
            )
        return Tag(cursor.lastrowid, tag.name)

    def update(self, tag: Tag) -> Tag:
        with translate_db_errors(), self._connection:
            self._connection.execute(
                "UPDATE tags SET name = ? WHERE id = ?", (tag.name, tag.id)
            )
        return tag

    def delete(self, id: int) -> None:
        with translate_db_errors(), self._connection:
            self._connection.execute("DELETE FROM tags WHERE id = ?", (id,))
