# SmartBudget

Десктопний менеджер персональних фінансів: PySide6 + SQLite, працює без Інтернету.

## Можливості

- облік доходів і витрат, категорії та мітки;
- пошук і фільтрація за датами, сумою, категорією, міткою та описом;
- місячні ліміти витрат із попередженням про перевищення;
- діаграма структури витрат, експорт у CSV;
- попередження про незвичну суму витрати (Z-score або IQR за останні 90 днів).

## Запуск із коду

Потрібні Python 3.12+ та [Poetry](https://python-poetry.org/).

```bash
poetry install
poetry run smart-budget
```

База даних створюється у `data/smart_budget.db`.

## Демонстраційні дані

```bash
poetry run python scripts/seed_demo.py
```

Додає операції за пів року, категорії, мітки та ліміти. Якщо в базі вже є дані,
скрипт зупиниться; з `--reset` стара база перейменовується на резервну копію.
Програму перед цим треба закрити. Для зібраного файлу вкажіть його базу:
`--db dist/data/smart_budget.db`.

## Перевірки

```bash
poetry run pytest
poetry run ruff check .
poetry run ruff format --check .
```

Після зміни форм у `app/ui/forms/*.ui` (Qt Designer):

```bash
poetry run python scripts/compile_ui.py
```

## Виконувані файли

PyInstaller не вміє крос-компіляцію: файл для Windows збирається на Windows,
для Linux — на Linux. Команди однакові:

```bash
poetry install
poetry run pyinstaller smart-budget.spec
```

Результат: `dist/smart-budget.exe` (Windows) або `dist/smart-budget` (Linux).

GitHub Actions (`.github/workflows/build.yml`) збирає обидва файли для кожного
Pull Request, тега `v*` або вручну. Готові файли лежать в артефактах запуску
`smart-budget-windows` і `smart-budget-linux`. Після завантаження на Linux:
`chmod +x smart-budget`.

Виконуваний файл зберігає базу в папці `data/` поруч із собою, тому кладіть його
в каталог, доступний на запис.

## Архітектура

| Шар | Каталог |
|---|---|
| Інтерфейс (Presentation) | `app/ui` |
| Бізнес-логіка (BLL) | `app/bll` |
| Доступ до даних (DAL) | `app/dal`, `app/db` |
| Моделі | `app/models` |

Алгоритм детектора (Z-score або IQR) вибирається в меню «Меню → Алгоритм перевірки»;
вибір зберігається в базі даних.
UML-діаграми: [docs/uml](docs/uml).

## Git

Робота ведеться в гілках `feature/*`, зміни об'єднуються через Pull Request.
