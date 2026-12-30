from datetime import date
from decimal import Decimal


def calculate_total_price(nightly_rate, checkin, checkout):
    checkin_date = date.fromisoformat(checkin)
    checkout_date = date.fromisoformat(checkout)

    nights = (checkout_date - checkin_date).days

    if nights <= 0:
        raise ValueError("Checkout must be after check-in")

    return Decimal(str(nightly_rate)) * nights


def is_placeholder_price(price):
    return Decimal(str(price)) == Decimal("9999")
