"""Компілює app/ui/forms/*.ui у app/ui/generated/ui_*.py.

Запуск після зміни форм: poetry run python scripts/compile_ui.py
"""

import subprocess
from pathlib import Path

UI_DIR = Path(__file__).resolve().parents[1] / "app" / "ui"


def main() -> None:
    for form in sorted((UI_DIR / "forms").glob("*.ui")):
        target = UI_DIR / "generated" / f"ui_{form.stem}.py"
        subprocess.run(["pyside6-uic", str(form), "-o", str(target)], check=True)
        print(f"{form.name} -> {target.name}")


if __name__ == "__main__":
    main()
