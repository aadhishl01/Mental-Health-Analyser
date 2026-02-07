from transformers import pipeline

class TextEmotionModel:
    def __init__(self):
        # Check if local model exists
        import os
        local_model_path = "models/text_sentiment_model"
        
        model_to_use = "bhadresh-savani/distilbert-base-uncased-emotion"
        model_to_use = "bhadresh-savani/distilbert-base-uncased-emotion"
        # if os.path.exists(local_model_path):
        #     print(f"Loading LOCALLY TRAINED model from {local_model_path}...")
        #     model_to_use = local_model_path
        # else:
        print(f"Loading default Hugging Face model: {model_to_use}...")
            
        try:
            self.classifier = pipeline("text-classification", model=model_to_use, return_all_scores=True)
        except Exception as e:
            print(f"Error loading text model: {e}")
            self.classifier = None
            
    def predict(self, text):
        if not self.classifier:
            return None
        
        results = self.classifier(text)
        # Pipeline output varies: [[{'label': 'joy', 'score': 0.9}]] or [{'label': 'joy', 'score': 0.9}]
        
        output_list = results
        if results and isinstance(results[0], list):
             output_list = results[0]
             
        # GoEmotions labels list (for mapping LABEL_X)
        go_emotions = ['admiration', 'amusement', 'anger', 'annoyance', 'approval', 'caring', 'confusion', 'curiosity', 'desire', 'disappointment', 'disapproval', 'disgust', 'embarrassment', 'excitement', 'fear', 'gratitude', 'grief', 'joy', 'love', 'nervousness', 'optimism', 'pride', 'realization', 'relief', 'remorse', 'sadness', 'surprise', 'neutral']

        scores = {}
        for item in output_list:
            if isinstance(item, dict):
                 label = item['label']
                 score = item['score']
                 
                 # Map LABEL_X to emotion name if needed
                 if label.startswith('LABEL_'):
                     try:
                         idx = int(label.split('_')[1])
                         if idx < len(go_emotions):
                             label = go_emotions[idx]
                     except:
                         pass
                         
                 scores[label] = score
            else:
                 print(f"Unexpected item format: {item}")
        
        return scores

# Singleton instance
text_model_instance = None

def get_text_model():
    global text_model_instance
    if text_model_instance is None:
        text_model_instance = TextEmotionModel()
    return text_model_instance
