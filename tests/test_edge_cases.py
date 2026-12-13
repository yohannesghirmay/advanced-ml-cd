
def test_single_word(client):
    response = client.post(
        "/predict",
        json={"text": "great"}
    )

    assert response.status_code == 200


def test_mixed_sentiment(client):
    response = client.post(
        "/predict",
        json={"text": "good but also bad"}
    )

    assert response.status_code == 200


def test_empty_text(client):
    response = client.post(
        "/predict",
        json={"text": ""}
    )

    assert response.status_code == 422


def test_missing_text(client):
    response = client.post(
        "/predict",
        json={}
    )

    assert response.status_code == 422


def test_large_text(client):
    response = client.post(
        "/predict",
        json={"text": "a" * 2001}
    )

    assert response.status_code == 422
