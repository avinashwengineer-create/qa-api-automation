
import uuid

import pytest
import requests


BASE_URL = "https://restful-booker.herokuapp.com"


@pytest.fixture
def api():
    session = requests.Session()
    session.headers.update({
        "Accept": "application/json",
        "Content-Type": "application/json"
    })

    yield session
    session.close()


def create_booking_payload(
    totalprice,
    depositpaid=True,
    checkin="2030-01-10",
    checkout="2030-01-14"
):
    unique_id = uuid.uuid4().hex[:8]

    return {
        "firstname": f"Test{unique_id}",
        "lastname": f"User{unique_id}",
        "totalprice": totalprice,
        "depositpaid": depositpaid,
        "bookingdates": {
            "checkin": checkin,
            "checkout": checkout
        },
        "additionalneeds": "Breakfast"
    }


def create_booking(api, payload):
    response = api.post(
        f"{BASE_URL}/booking",
        json=payload,
        timeout=15
    )

    assert response.status_code == 200, response.text
    booking_id = response.json().get("bookingid")
    assert type(booking_id) is int

    return booking_id


def get_booking(api, booking_id):
    response = api.get(
        f"{BASE_URL}/booking/{booking_id}",
        timeout=15
    )

    assert response.status_code == 200, response.text
    return response.json()


def get_auth_token(api):
    response = api.post(
        f"{BASE_URL}/auth",
        json={
            "username": "admin",
            "password": "password123"
        },
        timeout=15
    )

    assert response.status_code == 200, response.text
    token = response.json().get("token")

    assert isinstance(token, str)
    assert token.strip()

    return token
