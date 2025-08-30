from pymongo import MongoClient
from datetime import datetime

# MongoDB bağlantısı
client = MongoClient("mongodb://127.0.0.1:27017/")
db = client["assistant_db"]

# Kullanıcı koleksiyonu
users = db["users"]
commands = db["commands"]
notes = db["notes"]
conversations = db["conversations"]
training_buffer = db["training_buffer"]

# Kullanıcıyı getir
def get_user(user_name=None):
    """ Eğer user_name belirtilmişse, o kullanıcıyı getir. Aksi halde varsayılan kullanıcıyı döndür. """
    if user_name:
        return users.find_one({"name": user_name})
    return users.find_one()


# Yeni kullanıcı ekle
def save_user(name, surname):
    users.insert_one({"name": name, "surname": surname})

# Kullanıcı komutlarını kaydet
def save_command(user_name, command):
    commands.insert_one({
        "user": user_name,
        "command": command,
        "timestamp": datetime.now()
    })

# Kullanıcı komutlarını getir
def get_commands(user_name):
    return list(commands.find({"user": user_name}))

# Not ekleme fonksiyonu
def save_note(user_name, note):
    notes.insert_one({
        "user": user_name,
        "note": note,
        "timestamp": datetime.now()
    })

# Kullanıcının tüm notlarını getirme
def get_notes(user_name):
    return list(notes.find({"user": user_name}))

# Konuşma kaydetme fonksiyonu
def save_conversation(user_name, user_input, assistant_response):
    conversations.insert_one({
        "user": user_name,
        "user_input": user_input,
        "assistant_response": assistant_response,
        "timestamp": datetime.now()
    })

# Kullanıcının tüm konuşmalarını getirme
def get_conversations(user_name):
    return list(conversations.find({"user": user_name}))

training_buffer = db["training_buffer"]

def add_training_data(user_name, file_path):
    """ Kullanıcının konuşmasını bekleme listesine ekler. """
    training_buffer.insert_one({"user": user_name, "file_path": file_path})

def get_training_data(user_name, threshold=5):
    """ Kullanıcının yeterli sayıda yeni konuşması olup olmadığını kontrol eder. """
    data = list(training_buffer.find({"user": user_name}))
    if len(data) >= threshold:
        return data
    return None

def clear_training_data(user_name):
    """ Eğitime giren verileri temizler. """
    training_buffer.delete_many({"user": user_name})
