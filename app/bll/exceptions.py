class ValidationError(Exception):
    """Некоректні дані, введені користувачем."""


class CategoryError(Exception):
    pass


class CategoryValidationError(CategoryError, ValidationError):
    pass


class DuplicateCategoryError(CategoryValidationError):
    def __init__(self, name: str) -> None:
        self.name = name
        super().__init__(f"Категорія «{name}» вже існує")


class CategoryInUseError(CategoryError):
    pass
