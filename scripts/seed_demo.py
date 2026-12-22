"""Заповнює базу демонстраційними даними.

    poetry run python scripts/seed_demo.py            # у порожню базу
    poetry run python scripts/seed_demo.py --reset    # стару базу зберегти в копію
    poetry run python scripts/seed_demo.py --db dist/data/smart_budget.db

Дати рахуються від сьогодні, тому дані придатні для демонстрації будь-коли.
"""

import argparse
import random
import sqlite3
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

from app.bll.budget_service import BudgetService
from app.bll.category_service import CategoryService
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.dal.budget_repository import BudgetRepository
from app.dal.category_repository import CategoryRepository
from app.dal.tag_repository import TagRepository
from app.dal.transaction_repository import TransactionRepository
from app.db.connection import connect, default_db_path, init_schema
from app.models import Category, CategoryType, Transaction

HISTORY_DAYS = 180

# назва: (кожні скільки днів, від грн, до грн, описи)
REGULAR_EXPENSES = {
    "Продукти": (3, 350, 750, ("Сільпо", "АТБ", "Ринок", "Novus")),
    "Транспорт": (2, 40, 120, ("Маршрутка", "Таксі", "Квиток на потяг")),
    "Комунальні послуги": (30, 1800, 2400, ("Світло, вода, газ",)),
    "Розваги": (9, 200, 600, ("Кіно", "Боулінг", "Концерт")),
}
# Категорія для порівняння алгоритмів: п'ять близьких сум і одна разова велика
COMPARISON_CATEGORY = "Кава та перекуси"
COMPARISON_AMOUNTS = (90, 95, 100, 105, 110, 1000)


def is_empty(connection: sqlite3.Connection) -> bool:
    return not any(
        connection.execute(f"SELECT 1 FROM {table} LIMIT 1").fetchone()
        for table in ("categories", "tags", "transactions")
    )


def seed(connection: sqlite3.Connection, today: date | None = None) -> int:
    """Додає демонстраційні дані через сервіси, повертає кількість операцій."""
    today = today or date.today()
    generator = random.Random(2026)

    category_repository = CategoryRepository(connection)
    tag_repository = TagRepository(connection)
    transaction_repository = TransactionRepository(connection)
    categories = CategoryService(category_repository)
    tags = TagService(tag_repository)
    transactions = TransactionService(
        transaction_repository, category_repository, tag_repository
    )
    budgets = BudgetService(
        BudgetRepository(connection), category_repository, transaction_repository
    )

    def category(name: str, kind: CategoryType) -> int:
        return categories.add_category(Category(None, name, kind)).id

    count = 0

    def add(category_id, hryvnias, days_ago, text, tag_ids=()) -> None:
        nonlocal count
        day = today - timedelta(days=days_ago)
        transactions.add_transaction(
            Transaction(None, category_id, hryvnias * 100, day, text, tag_ids)
        )
        count += 1

    card = tags.add_tag("Картка").id
    cash = tags.add_tag("Готівка").id
    family = tags.add_tag("Сім'я").id

    salary = category("Зарплата", CategoryType.INCOME)
    freelance = category("Фриланс", CategoryType.INCOME)
    for days_ago in range(5, HISTORY_DAYS, 30):
        add(salary, 32_000, days_ago, "Зарплата", (card,))
    for days_ago in range(17, HISTORY_DAYS, 55):
        add(freelance, generator.randint(40, 90) * 100, days_ago, "Замовлення")

    expense_ids = {}
    for name, (step, low, high, texts) in REGULAR_EXPENSES.items():
        expense_ids[name] = category(name, CategoryType.EXPENSE)
        for days_ago in range(0, HISTORY_DAYS, step):
            add(
                expense_ids[name],
                generator.randint(low, high),
                days_ago,
                generator.choice(texts),
                (generator.choice((card, cash)),),
            )

    comparison = category(COMPARISON_CATEGORY, CategoryType.EXPENSE)
    for index, amount in enumerate(COMPARISON_AMOUNTS):
        text = "Частування колег" if amount == 1000 else "Кава"
        add(comparison, amount, (len(COMPARISON_AMOUNTS) - index) * 4, text)

    travel = category("Подорожі", CategoryType.EXPENSE)
    add(travel, 7_500, 40, "Відпустка в Карпатах", (card, family))

    # Один ліміт гарантовано перевищений, два інші мають запас
    budgets.set_limit(expense_ids["Комунальні послуги"], 1_500_00)
    budgets.set_limit(expense_ids["Продукти"], 9_000_00)
    budgets.set_limit(expense_ids["Транспорт"], 2_500_00)
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--db", type=Path, default=default_db_path())
    parser.add_argument(
        "--reset",
        action="store_true",
        help="перейменувати наявну базу на резервну копію і створити нову",
    )
    args = parser.parse_args()

    if args.reset and args.db.exists():
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        backup = args.db.with_name(f"{args.db.stem}.backup-{stamp}.db")
        args.db.rename(backup)
        print(f"Стару базу збережено: {backup}")

    connection = connect(args.db)
    try:
        init_schema(connection)
        if not is_empty(connection):
            sys.exit(
                f"У базі {args.db} вже є дані. Запустіть з --reset, "
                "щоб зберегти її копію та створити нову."
            )
        count = seed(connection)
    finally:
        connection.close()
    print(f"Додано операцій: {count}. База: {args.db}")


if __name__ == "__main__":
    main()
