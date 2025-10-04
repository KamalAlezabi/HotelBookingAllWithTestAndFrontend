from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "<title>Hotel Booking</title>" in response.text


def test_search_hotels():
    response = client.get("/hotels/search?location=London")
    assert response.status_code == 200
    assert isinstance(response.json(), list)




def test_register_and_login():
    register_data = {
        "username": "testuser",
        "email": "testuser@example.com",
        "password": "testpass",
        "role": "USER"  # required if your UserCreate model includes role
    }

    # Register
    response = client.post("/auth/register", json=register_data)
    assert response.status_code in (200, 400)

    # Login
    response = client.post("/auth/login", json={
        "username": "testuser",
        "password": "testpass"
    })
    assert response.status_code == 200
    token = response.json().get("access_token")
    assert token is not None


def test_hotel_search_features_filter():
    response = client.get("/hotels/search?features=wifi&features=pool")
    assert response.status_code == 200
    hotels = response.json()
    assert isinstance(hotels, list)
