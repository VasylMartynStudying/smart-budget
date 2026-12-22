import sys
from pathlib import Path

import pytest

from app.dal.errors import DataAccessError
from app.db.connection import connect, default_db_path, init_schema


def test_corrupted_database_raises_data_access_error(tmp_path: Path) -> None:
    path = tmp_path / "broken.db"
    path.write_bytes(b"this is not a database" * 100)

    with pytest.raises(DataAccessError):
        init_schema(connect(path))


def test_default_db_path_in_source_tree() -> None:
    root = Path(__file__).resolve().parents[1]
    assert default_db_path() == root / "data" / "smart_budget.db"


def test_default_db_path_when_frozen(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "executable", str(tmp_path / "smart-budget"))

    assert default_db_path() == tmp_path.resolve() / "data" / "smart_budget.db"
