import librosa
import numpy as np

def extract_features(file_path):
    """ Ses dosyasından MFCC, Chroma ve Mel özelliklerini çıkarır. """
    y, sr = librosa.load(file_path, sr=22050)
    
    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13).mean(axis=1)
    chroma = librosa.feature.chroma_stft(y=y, sr=sr).mean(axis=1)
    mel = librosa.feature.melspectrogram(y=y, sr=sr).mean(axis=1)
    
    return np.hstack([mfcc, chroma, mel])
    