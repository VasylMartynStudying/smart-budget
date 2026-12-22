import csv
from pathlib import Path

from app.bll.money import format_amount
from app.bll.tag_service import TagService
from app.bll.transaction_service import TransactionService
from app.dal.category_repository import CategoryRepository
from app.models.category import CategoryType
from app.models.transaction import TransactionFilter

CSV_HEADERS = ("Дата", "Тип", "Категорія", "Сума, грн", "Мітки", "Опис")


class ReportService:
    def __init__(
        self,
        transactions: TransactionService,
        categories: CategoryRepository,
        tags: TagService,
    ) -> None:
        self._transactions = transactions
        self._categories = categories
        self._tags = tags

    def expense_structure(
        self, criteria: TransactionFilter | None = None
    ) -> list[tuple[str, int]]:
        """Пари (категорія, сума витрат) від найбільшої."""
        categories = {c.id: c for c in self._categories.get_all()}
        sums: dict[str, int] = {}
        for item in self._transactions.find(criteria):
            category = categories[item.category_id]
            if category.type is CategoryType.EXPENSE:
                sums[category.name] = sums.get(category.name, 0) + item.amount
        return sorted(sums.items(), key=lambda pair: pair[1], reverse=True)

    def export_csv(
        self, path: str | Path, criteria: TransactionFilter | None = None
    ) -> int:
        """Записує відібрані операції у CSV, повертає їх кількість."""
        categories = {c.id: c for c in self._categories.get_all()}
        tags = {t.id: t.name for t in self._tags.get_all()}
        rows = self._transactions.find(criteria)
        # utf-8-sig та «;», щоб Excel коректно відкривав кирилицю і колонки
        with open(path, "w", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(CSV_HEADERS)
            for item in rows:
                category = categories[item.category_id]
                writer.writerow(
                    (
                        item.created_at.isoformat(),
                        "Дохід" if category.type is CategoryType.INCOME else "Витрата",
                        self._safe(category.name),
                        format_amount(item.amount).replace(" ", ""),
                        self._safe(", ".join(tags[i] for i in item.tag_ids)),
                        self._safe(item.description),
                    )
                )
        return len(rows)

    @staticmethod
    def _safe(text: str) -> str:
        """Не дає табличному редактору виконати текст як формулу."""
        return f"'{text}" if text.startswith(("=", "+", "-", "@")) else text
