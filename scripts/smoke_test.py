"""Запускає зібраний застосунок і перевіряє, що він стартує та створює БД."""

import os
import subprocess
import sys
from pathlib import Path


def main() -> None:
    binary = Path(sys.argv[1]).resolve()
    environment = {**os.environ, "QT_QPA_PLATFORM": "offscreen"}
    # Якщо старт не вдасться, відкриється діалог помилки і спрацює timeout
    subprocess.run(
        [str(binary), "--smoke-test"], env=environment, check=True, timeout=90
    )
    database = binary.parent / "data" / "smart_budget.db"
    if not database.is_file():
        sys.exit(f"Базу даних не створено: {database}")
    database.unlink()
    database.parent.rmdir()
    print("OK")


if __name__ == "__main__":
    main()
