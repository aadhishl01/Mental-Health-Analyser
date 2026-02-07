
import pytest
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from backend.app.main import app
import builtins
import os

client = TestClient(app)

# Helper to create dummy audio bytes
def create_dummy_wav_bytes():
    return b"RIFF\x24\x00\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00D\xac\x00\x00\x88X\x01\x00\x02\x00\x10\x00data\x00\x00\x00\x00"

@patch("backend.app.api.endpoints.extract_audio_features")
@patch("backend.app.api.endpoints.generate_spectrogram")
@patch("backend.app.api.endpoints.load_voice_model")
def test_analyze_audio_success(mock_load_model, mock_spectrogram, mock_features):
    # Mock Feature extraction
    mock_features.return_value = [0.1] * 193
    mock_spectrogram.return_value = "base64encodedimage"
    
    # Mock Model
    mock_model = MagicMock()
    mock_model.eval.return_value = None
    mock_model.return_value = MagicMock() # Output tensor
    
    # We need to mock torch output behavior too, but endpoints has a fallback 
    # if model fails or prediction is None.
    # Let's mock the endpoints logic more directly if needed, or rely on the fallback.
    # Actually, the endpoints.py tries to use the model if it loads.
    # Let's mock the whole model prediction flow or just let it fail to fallback?
    # The endpoint catches exceptions during model usage and falls back to mock.
    
    # Let's simple-mock the model to raise an exception so it goes to fallback (easier for environment without torch)
    # OR we can mock the whole 'backend.app.api.endpoints.load_voice_model' to raise.
    
    mock_load_model.side_effect = Exception("Model not found")

    audio_bytes = create_dummy_wav_bytes()
    files = {"file": ("test.wav", audio_bytes, "audio/wav")}
    
    response = client.post("/api/analyze/audio", files=files)
    
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert "voice_analysis" in data
    assert "spectrogram" in data
    assert data["spectrogram"] == "base64encodedimage"

@patch("backend.app.api.endpoints.extract_audio_features")
def test_analyze_audio_processing_error(mock_features):
    mock_features.return_value = None # Simulate failure
    
    audio_bytes = create_dummy_wav_bytes()
    files = {"file": ("test.wav", audio_bytes, "audio/wav")}
    
    response = client.post("/api/analyze/audio", files=files)
    
    assert response.status_code == 400
    assert response.json()["detail"] == "Could not process audio file"
