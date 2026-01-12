from services.api_service import get_posts


def test_get_posts_status_code():
    response = get_posts()
    assert response.status_code == 200


def test_get_posts_response_body():
    response = get_posts()
    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0
    assert "title" in data[0]
    assert "body" in data[0]
