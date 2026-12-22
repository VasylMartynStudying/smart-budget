from app.bll.exceptions import ValidationError
from app.dal.tag_repository import TagRepository
from app.models.tag import Tag


class TagService:
    def __init__(self, repository: TagRepository) -> None:
        self._repository = repository

    def get_all(self) -> list[Tag]:
        return self._repository.get_all()

    def add_tag(self, name: str) -> Tag:
        return self._repository.add(Tag(None, self._validate_name(name)))

    def rename_tag(self, id: int, name: str) -> Tag:
        return self._repository.update(Tag(id, self._validate_name(name, id)))

    def delete_tag(self, id: int) -> None:
        self._repository.delete(id)

    def _validate_name(self, name: str, exclude_id: int | None = None) -> str:
        cleaned = name.strip()
        if not cleaned:
            raise ValidationError("Назва мітки не може бути порожньою")
        for tag in self._repository.get_all():
            if tag.name.casefold() == cleaned.casefold() and tag.id != exclude_id:
                raise ValidationError(f"Мітка «{cleaned}» вже існує")
        return cleaned
