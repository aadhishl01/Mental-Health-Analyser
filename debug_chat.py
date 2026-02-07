from backend.app.models.text_model import get_text_model
import sys
import os

# Add project root to path
sys.path.append(os.getcwd())

def test_model():
    print("Testing Text Model Loading...")
    try:
        model = get_text_model()
        if not model:
            print("FAILED: Model is None")
            return
            
        print("Model loaded successfully.")
        
        text = "I am feeling very sad today"
        print(f"Predicting text: {text}")
        
        results = model.predict(text)
        print(f"Result: {results}")
        
    except Exception as e:
        print("CRASHED during test:")
        print(e)
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_model()
