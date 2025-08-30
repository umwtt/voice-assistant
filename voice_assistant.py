import speech_recognition as sr
import pyttsx3
import time
from database import save_command

class VoiceAssistant:
    def __init__(self, user_name):
        self.user_name = user_name
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 170)
        #voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', "com.apple.speech.synthesis.voice.yelda.premium") #Türkçe  com.apple.speech.synthesis.voice.samantha


    def speak(self, text):
        """ Asistanın konuşmasını sağlar. """
        self.engine.say(text)
        self.engine.runAndWait()

    """         #Konuşma fonksiyonu
    def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170) #konuşma hızı
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[64].id) #Türkçe
    engine.say(text)
    engine.runAndWait() """

    def listen(self):
        """ Kullanıcının komutunu sesli olarak algılar. """
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)
        try:
            phrase = recognizer.recognize_google(audio, language="en-US").lower()
            print(f"User said: {phrase}")
            save_command(self.user_name, phrase)  # Komutu kaydet
            return phrase
        except sr.UnknownValueError:
            self.speak("Sorry, I didn't understand. Can you repeat?")
            return None
