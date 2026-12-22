from decimal import Decimal, InvalidOperation

from app.bll.exceptions import ValidationError

MAX_AMOUNT = 10**12  # 10 мільярдів гривень у копійках


def parse_amount(text: str) -> int:
    """Перетворює введений текст («1 234,50») на суму в копійках."""
    cleaned = "".join(text.split()).replace(",", ".")
    if not cleaned:
        raise ValidationError("Вкажіть суму")
    try:
        value = Decimal(cleaned)
    except InvalidOperation as exc:
        raise ValidationError(f"«{text.strip()}» не є числом") from exc
    if not value.is_finite():
        raise ValidationError(f"«{text.strip()}» не є числом")
    if value <= 0:
        raise ValidationError("Сума має бути більшою за нуль")
    if value > Decimal(MAX_AMOUNT) / 100:
        raise ValidationError("Сума завелика")
    if value != value.quantize(Decimal("0.01")):
        raise ValidationError("Сума може мати не більше двох знаків після коми")
    return int(value * 100)


def format_amount(amount: int) -> str:
    sign = "-" if amount < 0 else ""
    hryvnias, kopiykas = divmod(abs(amount), 100)
    return f"{sign}{hryvnias:,}".replace(",", " ") + f",{kopiykas:02d}"
