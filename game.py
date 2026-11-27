import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import time
import random
import sys

sys.stdout.reconfigure(encoding='utf-8')

duration = 3
sample_rate = 44100

words = [
    {"ru": "яблоко", "en": "apple"},
    {"ru": "книга", "en": "book"},
    {"ru": "стол", "en": "table"},
    {"ru": "стул", "en": "chair"},
    {"ru": "окно", "en": "window"},
    {"ru": "дверь", "en": "door"},
    {"ru": "солнце", "en": "sun"},
    {"ru": "вода", "en": "water"},
    {"ru": "хлеб", "en": "bread"},
    {"ru": "молоко", "en": "milk"},
    {"ru": "рука", "en": "hand"},
    {"ru": "нога", "en": "leg"},
]

def record_audio():
    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )
    sd.wait()
    wav.write("result.wav", sample_rate, recording)

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.AudioFile("result.wav") as source:
        audio = recognizer.record(source)
    try:
        text = recognizer.recognize_google(audio, language="en-US")
        return text.lower().strip()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as err:
        print("Error:", err)
        return ""

print("_" * 50)
print("Welcome! Duolingo-style speaking practice.")
print("_" * 50)
print("\nYou will see a Russian word. Speak its English translation.")
print("You have 3 seconds to speak after the prompt.\n")
time.sleep(3)

selected = random.sample(words, 3)
pending = selected[:]
incorrect_words = []

while pending or incorrect_words:
    if not pending:
        pending = incorrect_words[:]
        incorrect_words = []
        print("\n--- Repeating incorrect words ---\n")
    
    current = pending.pop(0)
    print(f"Word: {current['ru']}  ->  Say the English translation!")
    
    record_audio()
    spoken = recognize_speech()
    
    if spoken == current['en']:
        print(f"Correct! You said: {spoken}\n")
    else:
        print(f"Wrong. You said: '{spoken}'. Correct: {current['en']}\n")
        incorrect_words.append(current)

print("_" * 50)
print("Session complete! All words practiced.")
print("_" * 50)