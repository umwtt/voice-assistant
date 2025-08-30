from datetime import datetime
import webbrowser

#* Features
from database import get_notes, get_user, save_note, save_user
from voice_assistant import VoiceAssistant
from command_analyzer import analyze_commands, suggest_command, get_most_frequent_commands
from nlp_processor import identify_intent
from response_generator import generate_smart_response
from conversation_analyzer import analyze_topics
from database import save_conversation, add_training_data, get_training_data, clear_training_data
from voice_recorder import record_audio
from voice_trainer import train_voice_model
from voice_recognition import recognize_user

#* Commands 
from commands.weather import get_weather
from commands.news import get_news

def __init__():
    pass

def main():
    pass

# Kullanıcıyı sesle tanı
audio_file = record_audio("unknown_user")
predicted_user = recognize_user(audio_file)

# Tanınan kullanıcıyı getir
user = get_user(predicted_user)  

if user is None:
    print(f"New user detected: {predicted_user}! Please enter your full name.")
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    save_user(first_name, last_name)
    user = {"name": first_name, "surname": last_name}
    train_voice_model()  # Yeni kullanıcıyı eğit

# Asistanı başlat
assistant = VoiceAssistant(user["name"])

assistant.speak(f"Welcome, {user['name']}! How can I do?")

from command_analyzer import get_most_frequent_commands

# Kullanıcının en çok verdiği komutları öner
common_commands = get_most_frequent_commands(user["name"])
if common_commands:
    assistant.speak(f"You often say '{common_commands[0]}'. Would you like me to do it now?")

while True:
    command = assistant.listen()
    
    if command:
        intent = identify_intent(command)  # NLP ile komut niyetini belirle

        if intent == "analyze_command":
            analyze_commands(user["name"])  # Kullanıcı alışkanlıklarını analiz et

        elif intent == "analyze_topics":
            topics = analyze_topics(user["name"])
            assistant.speak(f"You often talk about these topics: {topics}")

        elif intent == "exit":
            assistant.speak("Goodbye!")
            break

        elif intent == "weather":
            assistant.speak("Which city's weather would you like to know?")
            city = assistant.listen()
            if city:
                weather_info = get_weather(city)
                assistant.speak(weather_info)

        elif intent == "time":
            current_time = datetime.now().strftime("%H:%M")
            assistant.speak(f"The time is currently {current_time}.")

        elif intent == "note":
            assistant.speak("What would you like to note?")
            note = assistant.listen()
            if note:
                save_note(assistant.user_name, note)
                assistant.speak("I have saved your note.")

        elif intent == "read_notes":
            notes = get_notes(assistant.user_name)   
            if notes:
                assistant.speak("Here are your notes:")
                for note in notes:
                    assistant.speak(note["note"])
            else:
                assistant.speak("You don't have any saved notes.")

        elif intent == "open_website":
            site_name = command.replace(command, "").strip()
            webbrowser.open_new_tab(f"https://www.{site_name}.com")
            assistant.speak(f"{site_name} is opening.")

        elif intent == "news":
            assistant.speak("Here are the latest news headlines:")
            news_list = get_news()
            for news in news_list:
                assistant.speak(news)

        elif intent == "update_model":
            assistant.speak("Training the model now...")
            train_voice_model()
            assistant.speak("The model has been updated successfully!")
            

        else:
            # Akıllı yanıt üret
            smart_response = generate_smart_response(user["name"], command)
            assistant.speak(smart_response)

            # Konuşmayı kaydet
            save_conversation(user["name"], command, smart_response)

            # Kullanıcının konuşmalarını bekleme listesine ekleyelim
            add_training_data(user["name"], command)

            # Yeni veriler birikmiş mi kontrol edelim
            new_training_data = get_training_data(user["name"])

            if new_training_data:
                assistant.speak(f"I have collected {len(new_training_data)} new voice samples. Should I train the model now?")
                confirmation = assistant.listen()

                if "yes" in confirmation.lower():
                    assistant.speak("Training the model now...")
                    train_voice_model()
                    clear_training_data(user["name"])
                    assistant.speak("The model has been updated successfully!")
                else:
                    assistant.speak("Okay, I will wait for more data before training.")


