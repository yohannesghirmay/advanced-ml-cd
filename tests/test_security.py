
def test_invalid_type(client):
    response = client.post(
        "/predict",
        json={"text": 12345}
    )

    assert response.status_code == 422


def test_html_input(client):
    response = client.post(
        "/predict",
        json={"text": "<script>alert('bad')</script>"}
    )

    assert response.status_code == 200


def test_sql_input(client):
    response = client.post(
        "/predict",
        json={"text": "'; DROP TABLE users; --"}
    )

    assert response.status_code == 200


def test_control_character(client):
    response = client.post(
        "/predict",
        json={"text": "hello\u0000world"}
    )

    assert response.status_code == 422
