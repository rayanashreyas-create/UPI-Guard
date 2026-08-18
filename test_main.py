from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
HEADER = {"X-API-KEY": "super-secret-api-key"}

def test_unauthorized_access():
    response = client.post("/analyze", json={"user": "user_alpha", "amount": 1000})
    assert response.status_code in [401, 403]  # Depending on FastAPI version, it may return 401 or 403
    

def test_high_risk_blocked():
    response = client.post("/analyze", headers=HEADER, json={"user": "user_beta", "amount": 60000}) 
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "Blocked"

def test_medium_risk_review():
    response = client.post("/analyze", headers=HEADER, json={"user": "user_gamma", "amount": 15000})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "Review"

def test_low_risk_approved():
    response = client.post("/analyze", headers=HEADER, json={"user": "user_alpha", "amount": 5000})
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "Approved"
    
def test_get_transactions():
    response = client.get("/transactions")
    assert response.status_code == 200
    