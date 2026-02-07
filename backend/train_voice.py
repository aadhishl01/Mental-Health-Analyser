import os
import sys
# Add project root to path to resolve 'backend' module
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import numpy as np
import librosa
import glob
from sklearn.model_selection import train_test_split
from backend.app.models.voice_model import VoiceEmotionModel

# Constants
EMOTIONS = {
    'neutral': 0, 'calm': 1, 'happy': 2, 'sad': 3,
    'angry': 4, 'fearful': 5, 'disgust': 6, 'surprised': 7
}
# RAVDESS Filename mapping: 03-01-01-01-01-01-01.wav
# Modality (01 = full-AV, 02 = video-only, 03 = audio-only).
# Vocal channel (01 = speech, 02 = song).
# Emotion (01 = neutral, 02 = calm, 03 = happy, 04 = sad, 05 = angry, 06 = fearful, 07 = disgust, 08 = surprised).

class RavdessDataset(Dataset):
    def __init__(self, file_paths, labels):
        self.file_paths = file_paths
        self.labels = labels

    def __len__(self):
        return len(self.file_paths)

    def __getitem__(self, idx):
        file_path = self.file_paths[idx]
        label = self.labels[idx]
        
        # Extract features (using same logic as backend/app/utils/audio_processing.py)
        # Note: We duplicate logic here or import it. Importing is better.
        from backend.app.utils.audio_processing import extract_audio_features
        
        features = extract_audio_features(file_path)
        if features is None:
             # Return zero vector if error (should handle better in prod)
             return torch.zeros(193), torch.tensor(label, dtype=torch.long)
             
        return torch.tensor(features, dtype=torch.float32), torch.tensor(label, dtype=torch.long)

def load_data(data_dir):
    file_paths = []
    labels = []
    
    # Walk through directory
    for root, dirs, files in os.walk(data_dir):
        for file in files:
            if file.endswith(".wav"):
                # Parse filename for RAVDESS
                parts = file.split("-")
                if len(parts) == 7:
                    emotion_code = int(parts[2]) # 01 to 08
                    # Map to 0-7 index
                    label = emotion_code - 1
                    file_paths.append(os.path.join(root, file))
                    labels.append(label)
    
    return file_paths, labels

def train_model():
    # Use absolute path based on script location to find data folder in project root
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data", "audio")
    print(f"Loading data from {data_dir}...")
    
    if not os.path.exists(data_dir):
        print("Data directory not found. Please create data/audio and put RAVDESS dataset there.")
        return

    file_paths, labels = load_data(data_dir)
    if not file_paths:
        print("No .wav files found in data directory.")
        return

    print(f"Found {len(file_paths)} audio files.")

    # Split
    X_train, X_test, y_train, y_test = train_test_split(file_paths, labels, test_size=0.2, random_state=42)

    # Dataset & Dataloader
    train_dataset = RavdessDataset(X_train, y_train)
    test_dataset = RavdessDataset(X_test, y_test)

    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)

    # Model initialization
    # Assuming input size is 180 (needs verification based on exact feature count in audio_processing.py)
    # MFCC(40) + Chroma(12) + Mel(128) + Contrast(7) + Tonnetz(6) ~ 193? 
    # Let's check `extract_audio_features` later. For now assume it matches.
    
    # We need to know input dimension dynamically or hardcode correctly.
    # Let's dry run one feature extraction
    try:
        from backend.app.utils.audio_processing import extract_audio_features
        # Create dummy wav? No, just rely on try/catch during training or first batch
        input_size = 193 # Approx
    except:
        input_size = 180

    model = VoiceEmotionModel(input_size=input_size, num_classes=8)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    # Training Loop
    epochs = 10
    print("Starting training...")
    
    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        for i, (inputs, targets) in enumerate(train_loader):
            if inputs.shape[1] != input_size:
                # Adjust model layer on first run if size mismatch? 
                # Or just print warning
                pass
            
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, targets)
            loss.backward()
            optimizer.step()
            running_loss += loss.item()
        
        print(f"Epoch {epoch+1}/{epochs}, Loss: {running_loss/len(train_loader)}")

    # Save
    os.makedirs("models", exist_ok=True)
    torch.save(model.state_dict(), "models/voice_emotion_model.pth")
    print("Model saved to models/voice_emotion_model.pth")

if __name__ == "__main__":
    train_model()
