import os
import wave
import random
import struct

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_DIR = os.path.join(DATA_DIR, "audio")
TEXT_DIR = os.path.join(DATA_DIR, "text")

os.makedirs(AUDIO_DIR, exist_ok=True)
os.makedirs(TEXT_DIR, exist_ok=True)

def create_dummy_wav(filename):
    """
    Creates a 1-second dummy .wav file with white noise.
    """
    filepath = os.path.join(AUDIO_DIR, filename)
    if os.path.exists(filepath):
        return

    sample_rate = 16000
    duration = 1  # seconds
    n_samples = sample_rate * duration
    
    with wave.open(filepath, 'w') as wav_file:
        wav_file.setnchannels(1) # Mono
        wav_file.setsampwidth(2) # 2 bytes per sample
        wav_file.setframerate(sample_rate)
        
        # Generate random white noise
        for _ in range(n_samples):
            value = random.randint(-32767, 32767)
            data = struct.pack('<h', value)
            wav_file.writeframes(data)
    print(f"Created dummy audio: {filename}")

def main():
    print("Setting up data directories...")
    
    # 1. Voice Data (RAVDESS) placeholders
    # Naming convention: 03-01-01-01-01-01-01.wav
    # Emotion is the 3rd part (01 to 08)
    print("Generating dummy RAVDESS-style audio files for testing...")
    
    emotions = range(1, 9) # 01 to 08
    for i in range(20): # Generate 20 random files
        emotion = random.choice(emotions)
        # 03-01-{emotion:02d}-01-01-01-{i:02d}.wav
        filename = f"03-01-{emotion:02d}-01-01-01-{i+1:02d}.wav"
        create_dummy_wav(filename)
    
    print("Done. You can now run 'python backend/train_voice.py' to test the training loop.")

    # 2. Text Data (GoEmotions)
    print("\nFor Text Data:")
    print("The training script 'backend/train_text.py' already contains dummy text data.")
    print("So you don't need to download anything for a quick test run!")

if __name__ == "__main__":
    main()
