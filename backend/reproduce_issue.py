
import sys
import os

# Add backend to path
sys.path.append(os.getcwd())

from backend.app.models.text_model import get_text_model
from backend.app.utils.text_processing import translate_text

def test_text(input_text):
    print(f"\n--- Testing: '{input_text}' ---")
    
    # Test Translation
    try:
        translated = translate_text(input_text)
        print(f"Translated: {translated}")
    except Exception as e:
        print(f"Translation Failed: {e}")
        translated = input_text

    # Test Prediction
    try:
        model = get_text_model()
        if not model:
            print("Model failed to load.")
            return

        scores = model.predict(translated)
        print("Scores:")
        # Sort by score
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        for label, score in sorted_scores[:5]: # Top 5
            print(f"  {label}: {score:.4f}")
            
    except Exception as e:
        print(f"Prediction Error: {e}")

if __name__ == "__main__":
    test_text("I am feeling very happy today!")
    test_text("I hate everything and I want to cry.")
    test_text("This is just a normal sentence.")
