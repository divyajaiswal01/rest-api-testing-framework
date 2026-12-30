"""Shared Pytest fixtures."""
import pytest

from utils.api_client import APIClient
from utils.test_data import booking_payload


@pytest.fixture(scope="session")
def api_client():
    client = APIClient()
    yield client
    client.close()


@pytest.fixture
def new_booking(api_client):
    """Create a booking for a test and attempt cleanup afterward."""
    response = api_client.post("/booking", json=booking_payload())
    assert response.status_code == 200, (
        f"Booking creation failed: {response.status_code} {response.text}"
    )
    booking_id = response.json()["bookingid"]

    yield booking_id

    # Best-effort cleanup. Cleanup should not hide the original test result.
    try:
        token_response = api_client.post(
            "/auth",
            json={"username": "admin", "password": "password123"},
        )
        token = token_response.json().get("token") if token_response.ok else None
        if token:
            api_client.delete(
                f"/booking/{booking_id}",
                headers={"Cookie": f"token={token}"},
            )
    except Exception:
        pass
