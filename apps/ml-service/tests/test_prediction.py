import os

from fastapi.testclient import TestClient

os.environ["LOAD_MODELS_ON_STARTUP"] = "false"

from app.main import app


def test_health_reports_clip_and_catboost_status() -> None:
    with TestClient(app) as client:
        response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "UP"
    assert "clip_loaded" in payload
    assert "catboost_available" in payload
    assert "catboost_artifact_loaded" in payload


def test_prediction_uses_raw_data_and_image_inputs() -> None:
    request = {
        "address": "10 Market Street",
        "city": "Warsaw",
        "country": "PL",
        "area_sqm": 70,
        "rooms": 3,
        "year_built": 2015,
        "image_urls": [],
    }

    with TestClient(app) as client:
        response = client.post("/api/v1/predict", json=request)

    assert response.status_code == 200
    payload = response.json()
    assert float(payload["estimated_value"]) > 0
    assert payload["currency"] == "EUR"
    assert payload["model_version"] == "scaffold-catboost-clip-v0.2"
    assert any("CatBoost raw-data path" in item for item in payload["explanation"])
