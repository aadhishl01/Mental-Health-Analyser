import librosa
import numpy as np
import matplotlib
matplotlib.use('Agg') # Use non-interactive backend
import matplotlib.pyplot as plt
import io
import base64

def extract_audio_features(file_path):
    """
    Extracts features from an audio file for emotion detection.
    Features: MFCC, Chroma, Mel Spectrogram, Spectral Contrast, Tonnetz.
    """
    try:
        # Try loading with duration first (faster)
        try:
           y, sr = librosa.load(file_path, duration=3, offset=0.5)
        except Exception as load_err:
           print(f"librosa.load with duration failed: {load_err}, trying full load")
           y, sr = librosa.load(file_path)

        # MFCC
        mfcc = np.mean(librosa.feature.mfcc(y=y, sr=sr, n_mfcc=40).T, axis=0)
        
        # Chroma
        chroma = np.mean(librosa.feature.chroma_stft(y=y, sr=sr).T, axis=0)
        
        # Mel Spectrogram
        mel = np.mean(librosa.feature.melspectrogram(y=y, sr=sr).T, axis=0)
        
        # Spectral Contrast
        contrast = np.mean(librosa.feature.spectral_contrast(S=np.abs(librosa.stft(y)), sr=sr).T, axis=0)
        
        # Tonnetz
        tonnetz = np.mean(librosa.feature.tonnetz(y=librosa.effects.harmonic(y), sr=sr).T, axis=0)
        
        return np.concatenate((mfcc, chroma, mel, contrast, tonnetz))
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error processing audio file {file_path}: {e}")
        return None

def generate_spectrogram(file_path):
    """
    Generates a Mel-Spectrogram of the audio file and returns it as a base64 string.
    """
    try:
        y, sr = librosa.load(file_path, duration=3, offset=0.5)
        plt.figure(figsize=(10, 4))
        S = librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128, fmax=8000)
        S_dB = librosa.power_to_db(S, ref=np.max)
        librosa.display.specshow(S_dB, x_axis='time', y_axis='mel', sr=sr, fmax=8000)
        plt.colorbar(format='%+2.0f dB')
        plt.title('Mel-frequency spectrogram')
        plt.tight_layout()
        
        # Save to buffer
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        plt.close()
        
        # Encode to base64
        image_base64 = base64.b64encode(buf.read()).decode('utf-8')
        return image_base64
    except Exception as e:
        print(f"Error generating spectrogram: {e}")
        return None
