from services.api_service import get_users


def test_get_users_status_code():
    response = get_users()
    assert response.status_code == 200


def test_get_users_response_body():
    response = get_users()
    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0
    assert "id" in data[0]
    assert "email" in data[0]
