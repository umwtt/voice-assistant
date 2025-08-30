import time

import wikipedia
import speech_recognition as sr
import pyttsx3
from datetime import datetime
import webbrowser

from pymongo import MongoClient

# Connect to MongoDB server
client = MongoClient("mongodb://127.0.0.1:27017/")

# Create database
db = client["assistant_db"]

# Collection to store user information (think of it like a table)
users = db["users"]

# Check if user exists
def get_user():
    return users.find_one()

# Add new user
def save_user(name, surname):
    users.insert_one({"name": name, "surname": surname})


class Voice_Assistant():
    def __init__(self):
        super().__init__()
        self.i = 0
        self.first_date()
        
    def first_date(self):
        self.name = get_user()

        if self.name is None:
            self.speak("Hello. I am Carla. I will always be here. What is your name?")
            self.response = sr.Recognizer()
            with sr.Microphone() as source:
                print("Listening...")
                audio = self.response.listen(source)
            try:
                self.phrase = self.response.recognize_google(audio, language="en-US")
                self.phrase = self.phrase.lower()
                print(self.phrase)
            except sr.UnknownValueError:
                self.speak("Sorry, I didn't understand. Could you please repeat?")
            
            self.name_list = self.phrase.split(" ")

            # Save user to MongoDB
            save_user(self.name_list[0], self.name_list[1])

            # Retrieve the saved user again
            self.name = get_user()
            self.greeting()
        else:
            self.greeting()

        
    def speak(self,say):
        self.engine = pyttsx3.init()
        self.engine.say(say)
        self.engine.runAndWait()

    def re_listen(self):
        self.response = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = self.response.listen(source)
        try:
            self.phrase = self.response.recognize_google(audio, language="en-US")
            self.phrase = self.phrase.lower()
            print(self.phrase)
        except sr.UnknownValueError:
            self.speak("You don't say anything.")
            self.phrase = "repeat"
        return self.phrase

    # Kullanıcı komutlarını saklamak için yeni koleksiyon oluştur
commands = db["commands"]

# Komutları MongoDB'ye kaydetme fonksiyonu
def save_command(user_name, command):
    commands.insert_one({
        "user": user_name,
        "command": command,
        "timestamp": datetime.now()
    })

# Güncellenmiş listen metodu
def listen(self):
    self.speak("How can I help you?")
    while(1):
        self.response = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = self.response.listen(source)
        if self.i == 3:
            self.speak("You didn't give a command three times, I'm closing the program.")
            time.sleep(1)
            self.speak("Good day, " + self.name["name"])
            break
        try:
            self.phrase = self.response.recognize_google(audio, language="en-US")
            self.phrase = self.phrase.lower()
            print(self.phrase)
            
            # Komutu MongoDB'ye kaydet
            save_command(self.name["name"], self.phrase)

        except sr.UnknownValueError:
            self.speak("You didn't say anything. I'm getting close to closing.")
            self.i += 1
            self.phrase = ""

        if len(self.phrase) != 0:
            self.i = 0

        if "open" in self.phrase:
            list = self.phrase.split(" ")
            a = list.index("open")
            if "." in list[a + 1]:
                webbrowser.open_new_tab("https://www." + list[a + 1])
            else:
                webbrowser.open_new_tab("https://www." + list[a + 1] + ".com")
            self.speak(list[a + 1] + " is opening.")

        elif "stop listening" in self.phrase:
            self.speak("How many seconds do you want me to stop listening?")
            try:
                a = int(self.re_listen())
                self.speak("Okay, I will not listen for " + str(a) + " seconds.")
                time.sleep(a)
                self.speak("I am ready to listen again.")
            except:
                pass

        elif "what is your name" in self.phrase:
            self.speak("My name is Carla.")

        elif "what time is it" in self.phrase:
            time_now = datetime.now().strftime("%H:%M:%S")
            self.speak("The time is currently {}".format(time_now))

        elif "carla" == self.phrase:
            self.speak("Yes, I am here " + self.name["name"] + ". I am listening.")

        elif "close" in self.phrase or "exit" in self.phrase:
            self.speak("I am closing.")
            time.sleep(1)
            self.speak("Good day, " + self.name["name"])
            break

        elif "search on google" in self.phrase:
            list = self.phrase.split(" ")
            a = list.index("search")
            search = " ".join(list[a + 1:])
            webbrowser.open_new_tab("https://www.google.com/search?q=" + search)
            self.speak("I am searching on Google for " + search + ".")

        elif "search on wikipedia" in self.phrase:
            list = self.phrase.split(" ")
            a = list.index("search")
            search = " ".join(list[a + 1:])
            try:
                sentence = wikipedia.summary(search, sentences=2)
                print(sentence)
                self.speak(sentence)
            except:
                self.speak("I couldn't find any information on this topic.")


       
assistant = Voice_Assistant()