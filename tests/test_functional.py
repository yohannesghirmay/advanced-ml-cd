
def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_positive_sentiment(client):
    response = client.post(
        "/predict",
        json={"text": "I love this excellent product"}
    )

    assert response.status_code == 200
    assert response.json()["sentiment"] == "positive"


def test_negative_sentiment(client):
    response = client.post(
        "/predict",
        json={"text": "This is a terrible product"}
    )

    assert response.status_code == 200
    assert response.json()["sentiment"] == "negative"


def test_neutral_sentiment(client):
    response = client.post(
        "/predict",
        json={"text": "The package arrived today"}
    )

    assert response.status_code == 200
