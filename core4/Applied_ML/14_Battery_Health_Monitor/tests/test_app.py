from app.app import app


def test_home_page_opens():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_api_returns_health():
    client = app.test_client()
    with open("examples/new_battery.csv", "rb") as file:
        response = client.post("/api/predict", data={"battery_data": file})
    assert response.status_code == 200
    assert response.json["status"] == "good"
