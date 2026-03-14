import speech_recognition as sr
import webbrowser 
import pyttsx3 
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import musicLibrary
import requests

recognizer = sr.Recognizer()
engine = pyttsx3.init()



def speak(text):
    engine.say(text)
    engine.runAndWait()

def record_audio():
    fs = 44100
    seconds = 3
    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
    sd.wait()

    recording = np.int16(recording * 32767)
    write("voice.wav", fs, recording)

    with sr.AudioFile("voice.wav") as source:
        audio = recognizer.record(source)

    return recognizer.recognize_google(audio)

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    




if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
       #Listen for the wake word "Jarvis"
       r = sr.Recognizer()
       


       print("Recognizing....")
       try:
           print("Listening...")
           word = record_audio()
           if word.lower() == "jarvis":
               #Listen for command
               print("Jarvis Active....")
              
               command = record_audio()
               processCommand(command)

       
       except Exception as e:
           print("Error; {0}".format(e))

