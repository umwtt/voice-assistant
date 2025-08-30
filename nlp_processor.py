import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download("punkt")

# Örnek komutlar ve niyetleri
COMMAND_PATTERNS = {
    "weather": ["what's the weather like", "tell me the weather", "how's the weather today"],
    "time": ["what time is it", "can you tell me the time", "current time"],
    "date": ["what's today's date", "tell me the date"],
    "note": ["take a note", "write this down", "remember this"],
    "read_notes": ["read my notes", "show me my notes", "what notes do I have"],
    "analyze_command": ["analyze my commands", "what do I usually say"],
    "analyze_topics": ["what do I talk about", "analyze my conversations", "what are my topics"],
    "exit": ["exit", "close", "goodbye", "get off", "shut down"],
    "open_website": ["search for", "open", "look up", "find"],
    "news": ["latest news", "news headlines", "what's new today"]
    
}

# Komutları vektörleştir
vectorizer = TfidfVectorizer()
vectorizer.fit([cmd for cmds in COMMAND_PATTERNS.values() for cmd in cmds])

def identify_intent(user_command):
    """ Kullanıcının komutunu en uygun kategoriyle eşleştirir. """
    command_vectors = vectorizer.transform([user_command])
    best_match = None
    best_score = 0

    for intent, patterns in COMMAND_PATTERNS.items():
        pattern_vectors = vectorizer.transform(patterns)
        similarity = cosine_similarity(command_vectors, pattern_vectors).max()

        if similarity > best_score:
            best_score = similarity
            best_match = intent

    return best_match if best_score > 0.5 else None
