from decimal import Decimal

from tests.conftest import (
    BASE_URL,
    create_booking,
    create_booking_payload,
    get_auth_token,
    get_booking,
)
from tests.helpers import calculate_total_price, is_placeholder_price


def test_authentication_and_patch_without_token(api):
    # Verify authentication with valid credentials.
    token = get_auth_token(api)
    assert token

    # Create a booking so the PATCH request targets an existing record.
    payload = create_booking_payload(totalprice=500)
    booking_id = create_booking(api, payload)

    # Do not send the token: this request should be rejected.
    response = api.patch(
        f"{BASE_URL}/booking/{booking_id}",
        json={"firstname": "UpdatedName"},
        timeout=15
    )

    assert response.status_code == 403


def test_create_booking_and_verify_all_fields(api):
    payload = create_booking_payload(
        totalprice=718.25,
        depositpaid=False,
        checkin="2030-02-01",
        checkout="2030-02-04"
    )

    booking_id = create_booking(api, payload)
    booking = get_booking(api, booking_id)

    assert booking["firstname"] == payload["firstname"]
    assert booking["lastname"] == payload["lastname"]

    assert type(booking["totalprice"]) in (int, float)
    assert Decimal(str(booking["totalprice"])) == Decimal("718.25")

    assert type(booking["depositpaid"]) is bool
    assert booking["depositpaid"] is False

    assert booking["bookingdates"] == payload["bookingdates"]
    assert booking["additionalneeds"] == payload["additionalneeds"]


def test_booking_price_calculation(api):
    nightly_rate = Decimal("89.95")
    checkin = "2030-03-01"
    checkout = "2030-03-05"

    expected_price = calculate_total_price(
        nightly_rate,
        checkin,
        checkout
    )

    assert expected_price == Decimal("359.80")

    payload = create_booking_payload(
        totalprice=float(expected_price),
        checkin=checkin,
        checkout=checkout
    )

    booking_id = create_booking(api, payload)
    booking = get_booking(api, booking_id)

    actual_price = Decimal(str(booking["totalprice"]))
    assert actual_price == expected_price


def test_placeholder_price_is_detected(api):
    payload = create_booking_payload(totalprice=9999)

    booking_id = create_booking(api, payload)
    booking = get_booking(api, booking_id)

    assert Decimal(str(booking["totalprice"])) == Decimal("9999")
    assert is_placeholder_price(booking["totalprice"]) is True
