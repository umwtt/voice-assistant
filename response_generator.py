import random
from database import get_conversations

def generate_smart_response(user_name, user_input):
    """ Kullanıcının geçmiş konuşmalarına dayalı akıllı yanıt üretir. """
    data = get_conversations(user_name)
    
    if not data:
        return "I'm still learning about you! Can you tell me more?"

    # Önceki konuşmalardan benzer bir giriş varsa ona göre yanıt üret
    for conversation in data:
        if user_input in conversation["user_input"]:
            return conversation["assistant_response"]
    
    # Genel yanıtlar
    generic_responses = [
        "That's interesting! Tell me more.",
        "I'm here to help. What else would you like to know?",
        "That sounds great! How do you feel about it?",
    ]
    
    return random.choice(generic_responses)
