from dataclasses import dataclass
from datetime import date


@dataclass
class Transaction:
    """Фінансова операція. Сума зберігається у копійках."""

    id: int | None
    category_id: int
    amount: int
    created_at: date
    description: str = ""
    tag_ids: tuple[int, ...] = ()


@dataclass(frozen=True)
class TransactionFilter:
    """Критерії відбору. None означає «без обмеження», межі включні."""

    date_from: date | None = None
    date_to: date | None = None
    amount_min: int | None = None
    amount_max: int | None = None
    category_id: int | None = None
    text: str = ""
    tag_id: int | None = None


@dataclass(frozen=True)
class Balance:
    income: int
    expense: int

    @property
    def total(self) -> int:
        return self.income - self.expense
