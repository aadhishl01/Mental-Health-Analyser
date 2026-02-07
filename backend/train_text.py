import torch
from torch.utils.data import Dataset, DataLoader
from torch.optim import AdamW
from transformers import DistilBertTokenizer, DistilBertForSequenceClassification
from sklearn.model_selection import train_test_split
import pandas as pd
import os
from tqdm import tqdm

# Example script to fine-tune DistilBERT on a dataset like GoEmotions

class TextDataset(Dataset):
    def __init__(self, texts, labels, tokenizer, max_len=128):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self):
        return len(self.texts)

    def __getitem__(self, idx):
        text = str(self.texts[idx])
        label = self.labels[idx]

        encoding = self.tokenizer(
            text,
            add_special_tokens=True,
            max_length=self.max_len,
            padding='max_length',
            truncation=True,
            return_attention_mask=True,
            return_tensors='pt',
        )

        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': torch.tensor(label, dtype=torch.long)
        }

def train_text_model():
    print("Initializing Text Model Training...")
    
    # 1. Load Data (Placeholder logic for GoEmotions CSV)
    # 1. Load Data (Placeholder logic for GoEmotions CSV)
    data_path = "data/text/goemotions.csv"
    if not os.path.exists(data_path):
        # Check alternative name
        alt_path = "data/text/go_emotions_dataset.csv"
        if os.path.exists(alt_path):
            data_path = alt_path

    texts = []
    labels = []
    
    if os.path.exists(data_path):
        print(f"Loading dataset from {data_path}...")
        try:
            df = pd.read_csv(data_path)
            # Handle different dataset formats
            if 'text' in df.columns:
                texts = df['text'].astype(str).tolist()
                
                # GoEmotions usually has one-hot columns or an 'id' list.
                # For simplicity, let's see if there's a 'label' column (integer 0-27)
                # If not, we might need to map them. 
                # Let's try to find a 'label' or 'emotion' column.
                if 'label' in df.columns:
                    labels = df['label'].tolist()
                    labels = [int(l) if str(l).isdigit() else 0 for l in labels]
                elif 'emotion' in df.columns:
                    labels = df['emotion'].tolist()
                    labels = [int(l) if str(l).isdigit() else 0 for l in labels]
                else:
                    # Check for one-hot columns. GoEmotions has 27 emotions.
                    # e.g., 'admiration', 'amusement', 'anger', 'annoyance', ...
                    possible_emotions = ['admiration', 'amusement', 'anger', 'annoyance', 'approval', 'caring', 'confusion', 'curiosity', 'desire', 'disappointment', 'disapproval', 'disgust', 'embarrassment', 'excitement', 'fear', 'gratitude', 'grief', 'joy', 'love', 'nervousness', 'optimism', 'pride', 'realization', 'relief', 'remorse', 'sadness', 'surprise', 'neutral']
                    found_cols = [c for c in possible_emotions if c in df.columns]
                    
                    if found_cols:
                        print(f"Found one-hot emotion columns: {len(found_cols)}")
                        # Argmax to get single label for demo purposes
                        # This assumes each row has at least one label. if mult-label, we take max or first.
                        # df[found_cols] is dataframe.
                        labels = df[found_cols].idxmax(axis=1).apply(lambda x: found_cols.index(x)).tolist()
                    else:
                        print("Could not find label columns. Using dummy labels.")
                        labels = [0] * len(texts)
            
            if not texts:
                 print("Warning: Parsed 0 texts.")
                 texts = ["Dummy text"] * 10
                 labels = [0] * 10
            else:
                print(f"Loaded {len(texts)} samples from CSV.")

            # Filter out corrupt data
            if len(texts) != len(labels):
                 min_len = min(len(texts), len(labels))
                 texts = texts[:min_len]
                 labels = labels[:min_len]
                
        except Exception as e:
            print(f"Error reading CSV: {e}")
            import traceback
            traceback.print_exc()
    else:
        print(f"Dataset not found at {data_path}. Using DUMMY data for demonstration.")
    
    # Use dummy data if no data loaded
    if not texts:
        texts = ["I feel sad", "I am happy", "I want to kill myself", "I am anxious"] * 10
        labels = [0, 1, 2, 3] * 10 # Mapped to emotions
    else:
        # LIMIT DATASET FOR DEMO PURPOSES
        # CPU training on full GoEmotions (50k+ rows) takes hours.
        # We limit to 1000 samples for a quick 5-min verification.
        max_samples = 1000
        if len(texts) > max_samples:
            print(f"Dataset is large ({len(texts)} samples). Limiting to {max_samples} for faster CPU training...")
            texts = texts[:max_samples]
            labels = labels[:max_samples]
    
    # Split
    train_texts, val_texts, train_labels, val_labels = train_test_split(texts, labels, test_size=0.2)
    
    # Determine num_labels dynamically
    unique_labels = set(labels)
    num_labels = len(unique_labels) if unique_labels else 4
    # Ensure num_labels covers the max index found (since labels are 0-indexed)
    if labels:
        max_label = max(labels)
        if max_label >= num_labels:
            num_labels = max_label + 1
            
    print(f"Initializing model with {num_labels} classes.")

    # Tokenizer & Model
    tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
    model = DistilBertForSequenceClassification.from_pretrained('distilbert-base-uncased', num_labels=num_labels) # Adjust num_labels

    train_dataset = TextDataset(train_texts, train_labels, tokenizer)
    train_loader = DataLoader(train_dataset, batch_size=8, shuffle=True) # Increased batch size

    optim = AdamW(model.parameters(), lr=5e-5)

    print("Starting training loop...")
    model.train()
    for epoch in range(3): # Epochs
        print(f"Epoch {epoch+1}/3")
        loop = tqdm(train_loader, leave=True)
        for batch in loop:
            optim.zero_grad()
            input_ids = batch['input_ids']
            attention_mask = batch['attention_mask']
            labels = batch['labels']
            
            outputs = model(input_ids, attention_mask=attention_mask, labels=labels)
            loss = outputs.loss
            loss.backward()
            optim.step()
            print(f"Loss: {loss.item()}")

    # Save
    save_path = "models/text_sentiment_model"
    model.save_pretrained(save_path)
    tokenizer.save_pretrained(save_path)
    print(f"Model saved to {save_path}")

if __name__ == "__main__":
    train_text_model()
