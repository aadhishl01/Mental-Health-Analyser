import re
from deep_translator import GoogleTranslator

def clean_text(text):
    """
    Cleans text for sentiment analysis.
    """
    text = text.lower()
    text = re.sub(r"http\S+|www\S+|https\S+", '', text, flags=re.MULTILINE)
    text = re.sub(r'\@\w+|\#','', text)
    return text

def translate_text(text):
    """
    Translates text to English if detected language is not English.
    """
    try:
        # Standard Google Translate via deep-translator
        translated = GoogleTranslator(source='auto', target='en').translate(text)
        return translated
    except Exception as e:
        print(f"Translation Error: {e}")
        text = re.sub(r'[^\w\s]', '', text)
        return text.strip()


# Placeholder for model loading
def analyze_text_sentiment_dummy(text):
    """
    Dummy function for testing without model.
    """
    cleaned = clean_text(text)
    # Simple keyword based logic for testing
    if any(word in cleaned for word in ['sad', 'depressed', 'kill', 'hate']):
        return {'label': 'High Risk', 'score': 0.9}
    elif any(word in cleaned for word in ['anxious', 'worry', 'scared']):
        return {'label': 'Medium Risk', 'score': 0.6}
    else:
        return {'label': 'Low Risk', 'score': 0.1}
