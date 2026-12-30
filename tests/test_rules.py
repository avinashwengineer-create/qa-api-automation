from decimal import Decimal

import pytest

from tests.helpers import (
    calculate_total_price,
    is_placeholder_price,
)


def test_price_calculation():
    result = calculate_total_price(
        Decimal("89.95"),
        "2030-03-01",
        "2030-03-05"
    )

    assert result == Decimal("359.80")


def test_placeholder_price():
    assert is_placeholder_price(9999) is True


def test_normal_price_is_not_placeholder():
    assert is_placeholder_price(500) is False


def test_invalid_checkout_date():
    with pytest.raises(ValueError):
        calculate_total_price(
            Decimal("89.95"),
            "2030-03-05",
            "2030-03-05"
        )
