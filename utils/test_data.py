"""Test data builders."""
from uuid import uuid4


def booking_payload() -> dict:
    """Return a valid booking with a unique first name."""
    return {
        "firstname": f"API{uuid4().hex[:8]}",
        "lastname": "Automation",
        "totalprice": 250,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-10",
            "checkout": "2027-01-15",
        },
        "additionalneeds": "Breakfast",
    }


def updated_booking_payload(firstname: str) -> dict:
    return {
        "firstname": firstname,
        "lastname": "Updated",
        "totalprice": 475,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2027-02-01",
            "checkout": "2027-02-05",
        },
        "additionalneeds": "Late checkout",
    }
