
import pytest


@pytest.mark.parametrize(
    "username, password, expected_token",
    [
        ("admin", "password123", True),
        ("admin", "wrongpassword", False),
        ("wronguser", "password123", False),
        ("wronguser", "wrongpassword", False),
    ]
)
@pytest.mark.regression
def test_authentication(username, password, expected_token, api_client):

    response = api_client.post(
        "/auth",
        json={
            "username": username,
            "password": password
        }
    )

    assert response.status_code == 200

    body = response.json()

    if expected_token:
        assert "token" in body
        assert isinstance(body["token"], str)
        assert body["token"]
    else:
        assert "token" not in body
        assert body.get("reason") == "Bad credentials"
