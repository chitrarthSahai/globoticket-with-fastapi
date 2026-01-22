from fastapi.testclient import TestClient
from globoticket.api import app
from datetime import date


# client = TestClient(app) # Removed this line as we are now using the client fixture from conftest.py

def test_get_event_with_client(client): #the client fixture is passed as an argument
    response = client.get("/event/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "product_code": "123456",
        "date": date(2024, 12, 31).isoformat(),
        "price": '50.0000000000'
    }

def test_get_event_404_with_client(client):
    response = client.get("/event/999")
    assert response.status_code == 404
    assert response.json() == {
        "detail": "No product with id 999"
    }