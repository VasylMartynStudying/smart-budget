from dataclasses import replace
from datetime import date
from typing import Protocol

from app.bll.exceptions import ValidationError
from app.bll.money import MAX_AMOUNT
from app.dal.category_repository import CategoryRepository
from app.dal.tag_repository import TagRepository
from app.dal.transaction_repository import TransactionRepository
from app.models.transaction import Balance, Transaction, TransactionFilter


class TransactionObserver(Protocol):
    def on_added(self, transaction: Transaction) -> None: ...

    def on_removed(self, transaction: Transaction) -> None: ...


class TransactionService:
    def __init__(
        self,
        transactions: TransactionRepository,
        categories: CategoryRepository,
        tags: TagRepository,
        observer: TransactionObserver | None = None,
    ) -> None:
        self._transactions = transactions
        self._categories = categories
        self._tags = tags
        self._observer = observer

    def get_by_id(self, id: int) -> Transaction | None:
        return self._transactions.get_by_id(id)

    def find(self, criteria: TransactionFilter | None = None) -> list[Transaction]:
        self._validate_filter(criteria)
        return self._transactions.find(criteria)

    def get_balance(self, criteria: TransactionFilter | None = None) -> Balance:
        self._validate_filter(criteria)
        return self._transactions.totals(criteria)

    def add_transaction(self, transaction: Transaction) -> Transaction:
        created = self._transactions.add(self.validate(transaction))
        if self._observer:
            self._observer.on_added(created)
        return created

    def update_transaction(self, transaction: Transaction) -> Transaction:
        previous = None if transaction.id is None else self.get_by_id(transaction.id)
        if previous is None:
            raise ValidationError("Операцію не знайдено")
        updated = self._transactions.update(self.validate(transaction))
        if self._observer:
            self._observer.on_removed(previous)
            self._observer.on_added(updated)
        return updated

    def delete_transaction(self, id: int) -> None:
        previous = self.get_by_id(id)
        self._transactions.delete(id)
        if self._observer and previous:
            self._observer.on_removed(previous)

    def validate(self, transaction: Transaction) -> Transaction:
        """Повертає очищену копію або кидає ValidationError."""
        amount = transaction.amount
        if not isinstance(amount, int) or amount <= 0:
            raise ValidationError("Сума має бути більшою за нуль")
        if amount > MAX_AMOUNT:
            raise ValidationError("Сума завелика")
        if not isinstance(transaction.created_at, date):
            raise ValidationError("Вкажіть дату операції")
        if self._categories.get_by_id(transaction.category_id) is None:
            raise ValidationError("Вибрана категорія не існує")
        tag_ids = tuple(sorted(set(transaction.tag_ids)))
        if not set(tag_ids) <= {tag.id for tag in self._tags.get_all()}:
            raise ValidationError("Вибрана мітка не існує")
        return replace(
            transaction,
            description=transaction.description.strip(),
            tag_ids=tag_ids,
        )

    @staticmethod
    def _validate_filter(criteria: TransactionFilter | None) -> None:
        if criteria is None:
            return
        if (
            criteria.date_from
            and criteria.date_to
            and criteria.date_from > criteria.date_to
        ):
            raise ValidationError("Початкова дата пізніша за кінцеву")
        if (
            criteria.amount_min is not None
            and criteria.amount_max is not None
            and criteria.amount_min > criteria.amount_max
        ):
            raise ValidationError("Мінімальна сума більша за максимальну")
