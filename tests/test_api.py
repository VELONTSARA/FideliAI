
import pytest

from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


# Données d'exemple d'un client
customer = {
    "gender": "Male",
    "SeniorCitizen": 0,
    "Partner": "Yes",
    "Dependents": "No",
    "tenure": 12,
    "PhoneService": "Yes",
    "MultipleLines": "No",
    "InternetService": "DSL",
    "OnlineSecurity": "No",
    "OnlineBackup": "Yes",
    "DeviceProtection": "No",
    "TechSupport": "No",
    "StreamingTV": "No",
    "StreamingMovies": "No",
    "Contract": "Month-to-month",
    "PaperlessBilling": "Yes",
    "PaymentMethod": "Electronic check",
    "MonthlyCharges": 50.5,
    "TotalCharges": 600.0
}

def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "FidéliAI" in response.text

def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["model_loaded"] is True


def test_prediction(client):

    response = client.post(
        "/predict",
        json=customer
    )

    assert response.status_code == 200

    result = response.json()

    assert result["churn"] in [0, 1]
    assert result["churn_label"] in ["Yes", "No"]
    assert 0 <= result["churn_probability"] <= 1
    assert result["risk"] in ["High", "Low"]


def test_invalid_data(client):

    invalid_customer = customer.copy()

    invalid_customer["SeniorCitizen"] = 5

    response = client.post(
        "/predict",
        json=invalid_customer
    )

    assert response.status_code == 422
