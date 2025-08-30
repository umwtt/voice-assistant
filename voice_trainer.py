import os
import numpy as np
import pickle
from sklearn.svm import SVC
from feature_extractor import extract_features

DATASET_PATH = "voice_dataset"
MODEL_PATH = "voice_model.pkl"

def train_voice_model():
    """ Kullanıcı seslerini kullanarak bir makine öğrenmesi modeli eğitir. """
    labels = []
    features = []

    for file in os.listdir(DATASET_PATH):
        if file.endswith(".wav"):
            user_name = file.replace(".wav", "")
            file_path = os.path.join(DATASET_PATH, file)
            feature_vector = extract_features(file_path)

            labels.append(user_name)
            features.append(feature_vector)

    if len(features) == 0:
        print("No training data found! Please record user voices first.")
        return

    # Modeli eğit
    model = SVC(kernel="linear", probability=True)
    model.fit(features, labels)

    # Modeli kaydet
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)
    
    print("Voice model trained and saved successfully!")

if __name__ == "__main__":
    train_voice_model()
