import speech_recognition as sr
def speech_text():
    recognizer = sr.Recognizer()
    with sr.AudioFile("audio.wav") as source:
        audio = recognizer.record(source)

    print("Converting speech to text...")
    try:
        text = recognizer.recognize_google(audio)
        print("Text:", text)
        return text
    except:
       print("Sorry,could not find clearly voice")


             