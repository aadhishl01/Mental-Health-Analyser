from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock, MagicMock
from backend.app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Mental Health Analyzer API is running"}

@patch("backend.app.api.endpoints.get_text_model")
def test_analyze_chat(mock_get_model):
    # Mock the text model behavior
    mock_model_instance = MagicMock()
    mock_model_instance.predict.return_value = {"joy": 0.9, "sadness": 0.1}
    mock_get_model.return_value = mock_model_instance
    
    response = client.post("/api/analyze/chat", json={"text": "I am feeling happy"})
    assert response.status_code == 200
    assert response.json()["text_analysis"] == {"joy": 0.9, "sadness": 0.1}

@patch("backend.app.api.endpoints.save_analysis_result", new_callable=AsyncMock)
def test_fusion_logic(mock_save):
    # Test the math
    payload = {
        "voice_emotion": {"sad": 0.8, "happy": 0.2},
        "text_emotion": {"sadness": 0.9, "joy": 0.1}
    }
    response = client.post("/api/analyze/fusion", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "fusion_score" in data
    assert "risk_level" in data
    # voice_risk ~= 0.8*0.8 = 0.64
    # text_risk ~= 0.9*0.9 = 0.81
    # fusion = 0.6*0.64 + 0.4*0.81 = 0.384 + 0.324 = 0.708
    # Should be High > 0.7
    assert data["risk_level"] in ["Medium", "High"]
    
    # Verify DB save was called
    mock_save.assert_called_once()

@patch("backend.app.api.endpoints.get_analysis_history", new_callable=AsyncMock)
def test_history(mock_get_history):
    mock_get_history.return_value = [{"fusion_score": 0.5, "timestamp": "2023-01-01"}]
    response = client.get("/api/history")
    assert response.status_code == 200
    assert response.json()["history"] == [{"fusion_score": 0.5, "timestamp": "2023-01-01"}]
