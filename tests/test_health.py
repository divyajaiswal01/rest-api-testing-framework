import pytest


@pytest.mark.smoke
def test_health_check_returns_created(api_client):
    response = api_client.get("/ping")

    assert response.status_code == 201
    assert response.text.strip().lower() == "created"
