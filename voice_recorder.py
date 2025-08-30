import sounddevice as sd
import wavio
import os

DATASET_PATH = "voice_dataset"

def record_audio(user_name, duration=3, sample_rate=22050):
    """ Kullanıcının sesini kaydedip dosyaya kaydeder. """
    if not os.path.exists(DATASET_PATH):
        os.makedirs(DATASET_PATH)

    file_path = f"{DATASET_PATH}/{user_name}.wav"
    
    print(f"Recording {duration} seconds of audio for {user_name}...")

    # Gerçek zamanlı ses kaydı al
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()  # Kaydın bitmesini bekle

    # WAV dosyasına kaydet
    wavio.write(file_path, recording, sample_rate, sampwidth=2)
    
    print(f"Audio saved at {file_path}")
    return file_path
