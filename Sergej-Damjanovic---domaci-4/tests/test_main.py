from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# 1. Sretan slučaj: Računanje cijene za 2 noćenja
def test_izracunaj_cijenu_uspjesno():
    response = client.post("/price", json={"nights": 2, "price_per_night": 100.0})
    assert response.status_code == 200
    assert response.json()["total"] == 200.0

# 2. Sretan slučaj: Računanje sa popustom od 10%
def test_izracunaj_cijenu_sa_popustom():
    response = client.post("/price", json={"nights": 10, "price_per_night": 50.0, "discount": 0.1})
    assert response.status_code == 200
    assert response.json()["total"] == 450.0  # 500 - 10%

# 3. Greška: Negativan broj noćenja nije dozvoljen
def test_greska_negativan_broj_nocenja():
    response = client.post("/price", json={"nights": -1, "price_per_night": 100.0})
    assert response.status_code == 422

# 4. Greška: Cijena ne može biti 0
def test_greska_cijena_nula():
    response = client.post("/price", json={"nights": 1, "price_per_night": 0})
    assert response.status_code == 422

# 5. Greška: Popust ne može biti veći od 1 (100%)
def test_greska_preveliki_popust():
    response = client.post("/price", json={"nights": 1, "price_per_night": 100.0, "discount": 1.5})
    assert response.status_code == 422

# 6. Sretan slučaj: Provjera dostupnosti standardne sobe
def test_provjeri_sobu_uspjesno():
    response = client.post("/check-room", json={"room_type": "standard", "date": "2026-12-01"})
    assert response.status_code == 200
    assert response.json()["available"] is True

# 7. Greška: Suite sobe su nedostupne
def test_greska_nedostupna_suite_soba():
    response = client.post("/check-room", json={"room_type": "suite", "date": "2026-12-01"})
    assert response.status_code == 400

# 8. Greška: Prazan naziv tipa sobe
def test_greska_prazan_tip_sobe():
    response = client.post("/check-room", json={"room_type": "", "date": "2026-12-01"})
    assert response.status_code == 422

# 9. Health check: Provjera da li API radi
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
