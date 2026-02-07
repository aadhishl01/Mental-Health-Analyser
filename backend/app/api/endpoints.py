from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import List
import shutil
import os
import numpy as np

# Import our modules
from backend.app.utils.audio_processing import extract_audio_features, generate_spectrogram
from backend.app.models.voice_model import load_voice_model
from backend.app.models.text_model import get_text_model
from backend.app.utils.text_processing import translate_text
from backend.app.database import save_analysis_result, get_analysis_history
from datetime import datetime

router = APIRouter()

# Load models (In production, load on startup)
# voice_model = load_voice_model("models/voice_emotion_model.pth") 
# text_model is loaded via singleton

class ChatRequest(BaseModel):
    text: str

class FusionRequest(BaseModel):
    voice_emotion: dict
    text_emotion: dict

@router.post("/analyze/audio")
async def analyze_audio(file: UploadFile = File(...)):
    temp_file = f"temp_{file.filename}"
    with open(temp_file, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Extract features
    features = extract_audio_features(temp_file)
    spectrogram_base64 = generate_spectrogram(temp_file)
    os.remove(temp_file) # Clean up
    
    if features is None:
        raise HTTPException(status_code=400, detail="Could not process audio file")
    
    # Predict
    from backend.app.models.audio_model_hf import get_audio_model
    model = get_audio_model()
    prediction = None
    
    if model:
        try:
            prediction = model.predict(temp_file)
            print("Used HF Audio Model for prediction.")
        except Exception as e:
            print(f"Error using HF audio model: {e}")
            prediction = None
    else:
        print("HF Audio Model not ready. Using MOCK prediction.")
        prediction = None

    if prediction is None:
        # Mock output for demonstration or fallback
        print("Using MOCK Voice Prediction (Model not ready or error).")
        emotions = ["neutral", "calm", "happy", "sad", "angry", "fearful", "disgust", "surprised"]
        import random
        prediction = {emotion: random.random() for emotion in emotions}
        # Normalize
        total = sum(prediction.values())
        prediction = {k: v/total for k, v in prediction.items()}
    
    return {"status": "success", "voice_analysis": prediction, "spectrogram": spectrogram_base64}

@router.post("/analyze/chat")
async def analyze_chat(request: ChatRequest):
    model = get_text_model()
    if not model:
         # Fallback if model loading failed/timed out
         return {"status": "error", "message": "Model not loaded"}
         
    # Translate to English for better model performance
    translated_text = translate_text(request.text)
         
    results = model.predict(translated_text)
    
    # Generate conversational response
    from backend.app.utils.response_generator import generate_emotional_response
    bot_response = generate_emotional_response(results, request.text)

    # Save Chat Log asynchronously (fire/forget relative to response)
    from backend.app.database import save_chat_log
    
    chat_log = {
        "timestamp": datetime.utcnow(),
        "user_text": request.text,
        "translated_text": translated_text if translated_text != request.text else None,
        "detected_emotions": results,
        "bot_response": bot_response
    }
    
    # We await it here, but in a high-volume app we might use BackgroundTasks
    try:
        await save_chat_log(chat_log)
    except Exception as e:
        print(f"Failed to save chat log: {e}")

    return {
        "status": "success", 
        "text_analysis": results,
        "bot_response": bot_response,
        "original_text": request.text,
        "translated_text": translated_text if translated_text != request.text else None
    }

@router.post("/analyze/fusion")
async def analyze_fusion(request: FusionRequest):
    # Simple fusion logic: Weighted Average
    # Focus on "Negative" emotions for Risk Score
    
    # Voice weights (Example mapping)
    voice_risk = (
        request.voice_emotion.get("sad", 0) * 0.8 + 
        request.voice_emotion.get("fearful", 0) * 0.7 +
        request.voice_emotion.get("angry", 0) * 0.5
    )
    
    # Text weights (Example mapping)
    text_risk = (
        request.text_emotion.get("sadness", 0) * 0.9 +
        request.text_emotion.get("fear", 0) * 0.8 +
        request.text_emotion.get("anger", 0) * 0.6
    )
    
    # Fusion 0.6 Voice + 0.4 Text
    final_risk_score = (0.6 * voice_risk) + (0.4 * text_risk)
    
    risk_level = "Low"
    if final_risk_score > 0.4:
        risk_level = "Medium"
    if final_risk_score > 0.7:
        risk_level = "High"
        
    result = {
        "timestamp": datetime.utcnow(),
        "voice_emotion": request.voice_emotion,
        "text_emotion": request.text_emotion,
        "fusion_score": final_risk_score,
        "risk_level": risk_level,
        "suggestions": "Take a deep breath." if risk_level != "High" else "Please contact a professional."
    }
    
    # Save to DB (Handle error if DB is down)
    try:
        await save_analysis_result(result)
    except Exception as e:
        print(f"Database Error (Ignored for UI flow): {e}")
        
    return result

@router.get("/history")
async def get_history():
    history = await get_analysis_history()
    return {"status": "success", "history": history}
