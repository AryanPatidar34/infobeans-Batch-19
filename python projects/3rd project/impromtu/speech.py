import speech_recognition as sr

recognizer = sr.Recognizer()

with sr.AudioFile("test.wav") as source:
    audio = recognizer.record(source)

print("Converting speech to text...")

try:
    text = recognizer.recognize_google(audio)
    print("Text:", text)

except sr.UnknownValueError:
    print("Sorry, I could not understand the audio.")

except sr.RequestError as e:
    print("Speech recognition service error:", e)