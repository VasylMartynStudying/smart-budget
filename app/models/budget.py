from dataclasses import dataclass

from app.models.category import Category


@dataclass(frozen=True)
class BudgetStatus:
    """Стан бюджету категорії за місяць. Суми в копійках."""

    category: Category
    limit: int | None
    spent: int

    @property
    def exceeded(self) -> bool:
        return self.limit is not None and self.spent > self.limit
