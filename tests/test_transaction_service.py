from datetime import date

import pytest

from app.bll.category_service import CategoryService
from app.bll.exceptions import CategoryInUseError, ValidationError
from app.bll.transaction_service import TransactionService
from app.models.category import Category, CategoryType
from app.models.transaction import Transaction, TransactionFilter


def make(category: Category, amount: int = 100, day: int = 1, text: str = ""):
    assert category.id is not None
    return Transaction(None, category.id, amount, date(2026, 12, day), text)


def test_crud(transaction_service: TransactionService, food: Category) -> None:
    created = transaction_service.add_transaction(make(food, text="  Хліб "))
    assert created.id is not None
    assert created.description == "Хліб"

    created.amount = 250
    transaction_service.update_transaction(created)
    assert transaction_service.get_by_id(created.id) == created

    transaction_service.delete_transaction(created.id)
    assert transaction_service.find() == []


def test_balance(
    transaction_service: TransactionService, salary: Category, food: Category
) -> None:
    transaction_service.add_transaction(make(salary, 100_000))
    transaction_service.add_transaction(make(food, 30_000))
    transaction_service.add_transaction(make(food, 5_050))

    balance = transaction_service.get_balance()

    assert (balance.income, balance.expense, balance.total) == (100_000, 35_050, 64_950)


def test_filter_by_dates_includes_bounds(
    transaction_service: TransactionService, food: Category
) -> None:
    for day in (1, 5, 10, 15):
        transaction_service.add_transaction(make(food, day=day))

    found = transaction_service.find(
        TransactionFilter(date_from=date(2026, 12, 5), date_to=date(2026, 12, 10))
    )

    assert [t.created_at.day for t in found] == [10, 5]


def test_filter_by_amount_category_and_text(
    transaction_service: TransactionService, salary: Category, food: Category
) -> None:
    transaction_service.add_transaction(make(food, 500, text="МОЛОКО 100%"))
    transaction_service.add_transaction(make(food, 9_000, text="молоко"))
    transaction_service.add_transaction(make(salary, 500, text="Молоко"))

    found = transaction_service.find(
        TransactionFilter(amount_max=1_000, category_id=food.id, text="молоко")
    )

    assert [t.description for t in found] == ["МОЛОКО 100%"]


@pytest.mark.parametrize("amount", [-100, 0])
def test_non_positive_amount_rejected(
    transaction_service: TransactionService, food: Category, amount: int
) -> None:
    with pytest.raises(ValidationError):
        transaction_service.add_transaction(make(food, amount))


def test_empty_date_rejected(
    transaction_service: TransactionService, food: Category
) -> None:
    transaction = make(food)
    transaction.created_at = None  # type: ignore[assignment]

    with pytest.raises(ValidationError):
        transaction_service.add_transaction(transaction)


def test_unknown_category_rejected(transaction_service: TransactionService) -> None:
    with pytest.raises(ValidationError):
        transaction_service.add_transaction(
            Transaction(None, 999, 100, date(2026, 12, 1))
        )


def test_delete_category_with_links_blocked(
    transaction_service: TransactionService,
    category_service: CategoryService,
    food: Category,
) -> None:
    transaction_service.add_transaction(make(food))
    assert food.id is not None

    with pytest.raises(CategoryInUseError):
        category_service.delete_category(food.id)
    with pytest.raises(CategoryInUseError):
        category_service.update_category(
            Category(food.id, food.name, CategoryType.INCOME)
        )
