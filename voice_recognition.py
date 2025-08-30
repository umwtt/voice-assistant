import pickle
from feature_extractor import extract_features

MODEL_PATH = "voice_model.pkl"

def recognize_user(file_path):
    """ Ses dosyasına göre kullanıcıyı tanımlar. """
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    feature_vector = extract_features(file_path)
    predicted_user = model.predict([feature_vector])[0]

    return predicted_user
