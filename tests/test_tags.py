from datetime import date

import pytest

from app.bll.exceptions import ValidationError
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.models.category import Category
from app.models.transaction import Transaction, TransactionFilter


def test_tags_are_saved_filtered_and_removed(
    transaction_service: TransactionService,
    tag_service: TagService,
    food: Category,
) -> None:
    assert food.id is not None
    tag = tag_service.add_tag("Відпустка")
    assert tag.id is not None
    tagged = transaction_service.add_transaction(
        Transaction(None, food.id, 100, date(2026, 12, 1), tag_ids=(tag.id,))
    )
    transaction_service.add_transaction(
        Transaction(None, food.id, 200, date(2026, 12, 2))
    )

    assert transaction_service.find(TransactionFilter(tag_id=tag.id)) == [tagged]

    tag_service.delete_tag(tag.id)
    assert [t.tag_ids for t in transaction_service.find()] == [(), ()]


def test_duplicate_tag_ignores_case(tag_service: TagService) -> None:
    tag_service.add_tag("Дім")

    with pytest.raises(ValidationError):
        tag_service.add_tag(" дім ")


def test_unknown_tag_rejected(
    transaction_service: TransactionService, food: Category
) -> None:
    assert food.id is not None
    with pytest.raises(ValidationError):
        transaction_service.add_transaction(
            Transaction(None, food.id, 100, date(2026, 12, 1), tag_ids=(9,))
        )
