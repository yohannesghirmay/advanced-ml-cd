
def test_customer_review(client):

    response = client.post(
        "/predict",
        json={
            "text": "The delivery was fast and the service was amazing. I love it."
        }
    )

    assert response.status_code == 200

    result = response.json()

    assert result["sentiment"] == "positive"
    assert result["positive_score"] > result["negative_score"]
