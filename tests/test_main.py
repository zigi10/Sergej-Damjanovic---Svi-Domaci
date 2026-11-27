from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# 1. Srećan slučaj: Računanje cijene
def test_calculate_price_success():
    response = client.post("/price", json={"nights": 2, "price_per_night": 100.0})
    assert response.status_code == 200
    assert response.json()["total"] == 200.0

# 2. Srećan slučaj: Sa popustom
def test_calculate_price_with_discount():
    response = client.post("/price", json={"nights": 10, "price_per_night": 50.0, "discount": 0.1})
    assert response.status_code == 200
    assert response.json()["total"] == 450.0  # 500 - 10%

# 3. Greška: Negativan broj noćenja (granični slučaj)
def test_calculate_price_invalid_nights():
    response = client.post("/price", json={"nights": -1, "price_per_night": 100.0})
    assert response.status_code == 422  # Validation Error

# 4. Greška: Cijena 0 (granični slučaj)
def test_calculate_price_zero_price():
    response = client.post("/price", json={"nights": 1, "price_per_night": 0})
    assert response.status_code == 422

# 5. Greška: Popust veći od 1 (neispravan unos)
def test_calculate_price_invalid_discount():
    response = client.post("/price", json={"nights": 1, "price_per_night": 100.0, "discount": 1.5})
    assert response.status_code == 422

# 6. Srećan slučaj: Provjera sobe
def test_check_room_success():
    response = client.post("/check-room", json={"room_type": "standard", "date": "2026-12-01"})
    assert response.status_code == 200
    assert response.json()["available"] is True

# 7. Greška: Nedostupna soba (business logic error)
def test_check_room_unavailable():
    response = client.post("/check-room", json={"room_type": "suite", "date": "2026-12-01"})
    assert response.status_code == 400
    assert "nedostupne" in response.json()["detail"].lower()

# 8. Greška: Prazan tip sobe (neispravan unos)
def test_check_room_empty_type():
    response = client.post("/check-room", json={"room_type": "", "date": "2026-12-01"})
    assert response.status_code == 422

# 9. Health check
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"