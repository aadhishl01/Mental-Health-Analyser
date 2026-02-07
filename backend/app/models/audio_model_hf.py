
from transformers import pipeline
import traceback

class AudioEmotionModel:
    def __init__(self):
        # We use a known good model for SER (Speech Emotion Recognition)
        # Using a smaller optimized model if possible, but xlsr is standard
        self.model_id = "ehcalabres/wav2vec2-lg-xlsr-en-speech-emotion-recognition"
        print(f"Loading HF Audio Model: {self.model_id}...")
        
        try:
            self.classifier = pipeline("audio-classification", model=self.model_id)
        except Exception as e:
            print(f"Error loading audio model: {e}")
            traceback.print_exc()
            self.classifier = None

    def predict(self, file_path):
        if not self.classifier:
            print("Audio model not loaded.")
            return None
        
        try:
            # Pipeline accepts file path directly
            # top_k=None returns all scores
            results = self.classifier(file_path, top_k=None)
            
            # Format: [{'label': 'angry', 'score': 0.9}, ...]
            
            # Map labels if necessary. This model usually outputs:
            # anger, disgust, fear, happiness, sadness, neutral, surprise, calm (sometimes)
            
            scores = {}
            for item in results:
                label = item['label'].lower()
                score = item['score']
                scores[label] = score
                
            return scores
            
        except Exception as e:
            print(f"Prediction Error in HF Audio Model: {e}")
            traceback.print_exc()
            return None

# Singleton
audio_model_instance = None

def get_audio_model():
    global audio_model_instance
    if audio_model_instance is None:
        audio_model_instance = AudioEmotionModel()
    return audio_model_instance
