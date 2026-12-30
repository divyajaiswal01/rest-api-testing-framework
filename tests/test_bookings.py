
import pytest
from datetime import date
from jsonschema import validate


# --------------------------------------------------
# 1. GET BOOKING IDS
# --------------------------------------------------

@pytest.mark.regression
def test_get_booking_ids_returns_list(api_client):
    response = api_client.get("/booking")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


# --------------------------------------------------
# 2. GET EXISTING BOOKING
# --------------------------------------------------

@pytest.mark.regression
def test_get_existing_booking_returns_expected_fields(api_client, new_booking):
    response = api_client.get(f"/booking/{new_booking}")

    assert response.status_code == 200

    body = response.json()

    assert "firstname" in body
    assert "lastname" in body
    assert "totalprice" in body
    assert "depositpaid" in body
    assert "bookingdates" in body


# --------------------------------------------------
# 3. JSON SCHEMA VALIDATION
# --------------------------------------------------

@pytest.mark.regression
def test_booking_response_matches_json_schema(api_client, new_booking):
    response = api_client.get(f"/booking/{new_booking}")

    assert response.status_code == 200

    booking_schema = {
        "type": "object",
        "required": [
            "firstname",
            "lastname",
            "totalprice",
            "depositpaid",
            "bookingdates"
        ],
        "properties": {
            "firstname": {"type": "string"},
            "lastname": {"type": "string"},
            "totalprice": {"type": "integer"},
            "depositpaid": {"type": "boolean"},
            "bookingdates": {
                "type": "object",
                "required": ["checkin", "checkout"],
                "properties": {
                    "checkin": {"type": "string"},
                    "checkout": {"type": "string"}
                }
            },
            "additionalneeds": {"type": "string"}
        }
    }

    validate(instance=response.json(), schema=booking_schema)


# --------------------------------------------------
# 4. RESPONSE TIME VALIDATION
# --------------------------------------------------

@pytest.mark.regression
def test_get_booking_response_time(api_client, new_booking):
    response = api_client.get(f"/booking/{new_booking}")

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 5


# --------------------------------------------------
# 5. DATA TYPE VALIDATION
# --------------------------------------------------

@pytest.mark.regression
def test_get_booking_response_data_types(api_client, new_booking):
    response = api_client.get(f"/booking/{new_booking}")

    assert response.status_code == 200

    body = response.json()

    assert isinstance(body["firstname"], str)
    assert isinstance(body["lastname"], str)
    assert isinstance(body["totalprice"], int)
    assert isinstance(body["depositpaid"], bool)
    assert isinstance(body["bookingdates"], dict)
    assert isinstance(body["bookingdates"]["checkin"], str)
    assert isinstance(body["bookingdates"]["checkout"], str)


# --------------------------------------------------
# 6. CREATE BOOKING
# --------------------------------------------------

@pytest.mark.regression
def test_create_booking_returns_booking_id_and_data(api_client):
    payload = {
        "firstname": "Divya",
        "lastname": "Jaiswal",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-30",
            "checkout": "2027-01-02"
        },
        "additionalneeds": "Breakfast"
    }

    response = api_client.post("/booking", json=payload)

    assert response.status_code == 200

    body = response.json()

    assert "bookingid" in body
    assert isinstance(body["bookingid"], int)
    assert body["booking"]["firstname"] == "Divya"
    assert body["booking"]["lastname"] == "Jaiswal"


# --------------------------------------------------
# 7. UPDATE BOOKING USING PUT
# --------------------------------------------------

@pytest.mark.regression
def test_update_booking_with_put(api_client, new_booking):
    auth_response = api_client.post(
        "/auth",
        json={"username": "admin", "password": "password123"}
    )

    token = auth_response.json()["token"]

    payload = {
        "firstname": "Updated",
        "lastname": "User",
        "totalprice": 250,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2026-12-30",
            "checkout": "2027-01-05"
        },
        "additionalneeds": "Lunch"
    }

    response = api_client.put(
        f"/booking/{new_booking}",
        json=payload,
        headers={"Cookie": f"token={token}"}
    )

    assert response.status_code == 200
    assert response.json()["firstname"] == "Updated"


# --------------------------------------------------
# 8. PARTIAL UPDATE USING PATCH
# --------------------------------------------------

@pytest.mark.regression
def test_partial_update_booking_with_patch(api_client, new_booking):
    auth_response = api_client.post(
        "/auth",
        json={"username": "admin", "password": "password123"}
    )

    token = auth_response.json()["token"]

    payload = {
        "firstname": "Patched"
    }

    response = api_client.patch(
        f"/booking/{new_booking}",
        json=payload,
        headers={"Cookie": f"token={token}"}
    )

    assert response.status_code == 200
    assert response.json()["firstname"] == "Patched"


# --------------------------------------------------
# 9. NON-EXISTENT BOOKING
# --------------------------------------------------

@pytest.mark.regression
def test_get_nonexistent_booking_returns_404(api_client):
    response = api_client.get("/booking/999999999")

    assert response.status_code == 404


# --------------------------------------------------
# 10. DELETE BOOKING
# --------------------------------------------------

@pytest.mark.regression
def test_delete_booking(api_client, new_booking):
    auth_response = api_client.post(
        "/auth",
        json={"username": "admin", "password": "password123"}
    )

    token = auth_response.json()["token"]

    headers = {"Cookie": f"token={token}"}

    response = api_client.delete(
        f"/booking/{new_booking}",
        headers=headers
    )

    assert response.status_code == 201

    get_response = api_client.get(f"/booking/{new_booking}")

    assert get_response.status_code == 404


# --------------------------------------------------
# 11. REQUIRED FIELD VALIDATION
# --------------------------------------------------

@pytest.mark.regression
def test_get_booking_response_contains_required_fields(api_client, new_booking):
    response = api_client.get(f"/booking/{new_booking}")

    assert response.status_code == 200

    body = response.json()

    required_fields = [
        "firstname",
        "lastname",
        "totalprice",
        "depositpaid",
        "bookingdates"
    ]

    for field in required_fields:
        assert field in body, f"Missing required field: {field}"


# --------------------------------------------------
# 12. ACTUAL VALUE VALIDATION
# --------------------------------------------------

@pytest.mark.regression
def test_get_booking_response_values_are_not_empty(api_client, new_booking):
    response = api_client.get(f"/booking/{new_booking}")

    assert response.status_code == 200

    body = response.json()

    assert body["firstname"].strip() != ""
    assert body["lastname"].strip() != ""
    assert body["totalprice"] >= 0

    assert body["bookingdates"]["checkin"] != ""
    assert body["bookingdates"]["checkout"] != ""


# --------------------------------------------------
# 13. CHECKOUT DATE VALIDATION
# --------------------------------------------------

@pytest.mark.regression
def test_booking_checkout_date_is_after_checkin(api_client, new_booking):
    response = api_client.get(f"/booking/{new_booking}")

    assert response.status_code == 200

    body = response.json()
    dates = body["bookingdates"]

    checkin = date.fromisoformat(dates["checkin"])
    checkout = date.fromisoformat(dates["checkout"])

    assert checkout > checkin, (
        "Checkout date must be later than check-in date"
    )


# --------------------------------------------------
# 14. NEGATIVE TEST: MISSING FIRSTNAME
# --------------------------------------------------

@pytest.mark.regression
def test_create_booking_without_firstname(api_client):
    payload = {
        "lastname": "Jaiswal",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-30",
            "checkout": "2027-01-02"
        },
        "additionalneeds": "Breakfast"
    }

    response = api_client.post("/booking", json=payload)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    # Documents the observed Restful Booker behavior.
    assert response.status_code == 500


# --------------------------------------------------
# 15. NEGATIVE TEST: INVALID TOTALPRICE
# --------------------------------------------------

@pytest.mark.regression
def test_create_booking_with_invalid_totalprice(api_client):
    payload = {
        "firstname": "Divya",
        "lastname": "Jaiswal",
        "totalprice": "invalid",
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-30",
            "checkout": "2027-01-02"
        },
        "additionalneeds": "Breakfast"
    }

    response = api_client.post("/booking", json=payload)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 200

    body = response.json()

    # Documents the observed behavior:
    # Invalid string is converted to null.
    assert body["booking"]["totalprice"] is None



@pytest.mark.regression
def test_create_booking_with_invalid_depositpaid(api_client):
    payload = {
        "firstname": "Divya",
        "lastname": "Jaiswal",
        "totalprice": 150,
        "depositpaid": "yes",
        "bookingdates": {
            "checkin": "2026-12-30",
            "checkout": "2027-01-02"
        },
        "additionalneeds": "Breakfast"
    }

    response = api_client.post("/booking", json=payload)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)

    assert response.status_code == 200

    body = response.json()

    print("Created Booking:", body["booking"])

    assert body["booking"]["depositpaid"] is True


@pytest.mark.regression
def test_create_booking_with_invalid_checkin_date(api_client):
    payload = {
        "firstname": "Divya",
        "lastname": "Jaiswal",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "not-a-date",
            "checkout": "2027-01-02"
        },
        "additionalneeds": "Breakfast"
    }

    response = api_client.post("/booking", json=payload)

    print("Status Code:", response.status_code)
    print("Response Body:", response.text)
    
    assert response.status_code == 200

    body = response.json()

    print("Created Booking:", body["booking"])

    assert body["booking"]["bookingdates"]["checkin"] == "0NaN-aN-aN"