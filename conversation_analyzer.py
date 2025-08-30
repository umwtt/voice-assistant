import pandas as pd
from database import get_conversations
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

def analyze_topics(user_name, num_topics=3):
    """ Kullanıcının konuşmalarındaki ana konuları belirler. """
    data = get_conversations(user_name)
    if not data:
        return "No conversation history found."

    df = pd.DataFrame(data)
    user_texts = df["user_input"].tolist()

    # TF-IDF vektörleştirme
    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform(user_texts)

    # K-Means ile konuları kümeleme
    kmeans = KMeans(n_clusters=num_topics, random_state=42)
    kmeans.fit(X)

    # Küme başlıklarını çıkar
    topics = {}
    terms = vectorizer.get_feature_names_out()
    for i, center in enumerate(kmeans.cluster_centers_):
        topic_terms = [terms[idx] for idx in center.argsort()[-5:]]  # En önemli 5 kelimeyi al
        topics[f"Topic {i+1}"] = topic_terms

    return topics
