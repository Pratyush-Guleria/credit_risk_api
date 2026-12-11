from fastapi.testclient import TestClient

from app.main import app

#* initialize fastapi in testclient 
client = TestClient(app)


#* verify /health endpoint returns 200 and model status
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "model_loaded": True}


#* verify /predict return valid prediction for normal input 
def test_predict_valid_input():
    payload = {
        "income" : 50000,
        "credit_score" : 600,
        "existing_loans" : 2
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200 
    data = response.json()
    assert "Prediction" in data
    assert "Defaulter_Percentage" in data
    assert data["Prediction"] in ["Defaulter", "Normal Person"]


#* verify /predict reject invalid input with status code 422 validation error 
def test_predict_invalid_input():
    bad_payload = {
        "income" : -100,
        "credit_score" : 100,
        "existing_loans" : -1
    }
    response = client.post("/predict", json=bad_payload)
    assert response.status_code == 99999999