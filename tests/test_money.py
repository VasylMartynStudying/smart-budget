import pytest

from app.bll.exceptions import ValidationError
from app.bll.money import format_amount, parse_amount


@pytest.mark.parametrize(
    ("text", "expected"),
    [("10", 1000), ("1 234,50", 123450), ("0.01", 1)],
)
def test_parse_amount(text: str, expected: int) -> None:
    assert parse_amount(text) == expected


@pytest.mark.parametrize("text", ["", "abc", "-5", "0", "1.001", "nan", "inf", "1e30"])
def test_parse_amount_rejects_invalid(text: str) -> None:
    with pytest.raises(ValidationError):
        parse_amount(text)


def test_format_amount() -> None:
    assert format_amount(123456789) == "1 234 567,89"
    assert format_amount(-5) == "-0,05"
