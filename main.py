from googletrans import Translator
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
import time

duration = 5 # seconds of recording
sample_rate = 44100

print("_" * 20, "Welcome! Speech recog. there! Say something in 2 sec.", "_" * 20)
time.sleep(2)
print("\nSay!\n\n")

recording = sd.rec(
  int(duration * sample_rate), # длительность записи в сэмплах
  samplerate=sample_rate,      # частота дискретизации
  channels=1,                  # 1 — это моно
  dtype="int16")               # формат аудиоданных
sd.wait()  # ждём завершения записи

wav.write("result.wav", sample_rate, recording)
print("Recording is done!")

recognizer = sr.Recognizer()
translator = Translator()

with sr.AudioFile("result.wav") as source:
  audio = recognizer.record(source)

try:
  text = recognizer.recognize_google(audio, language="ru-RU")
  print("You said:\n\n", text, ".")

  translated = translator.translate(text, dest = 'en')
  print("На английском это:", translated.text)

except sr.UnknownValueError:
  print("Say correctly")
except sr.RequestError as err:
  print("Error: ", err)