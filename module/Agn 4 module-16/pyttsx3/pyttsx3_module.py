'''
import pyttsx3


engine=pyttsx3.init()


voices = engine.getProperty("voices")
for voice in voices:
    print(voice.id)
engine.setProperty("voices",voices[0].id)
engine.say("Aryan")   #engine.say() text ko bolne ke liye use hota hai.
engine.runAndWait()
'''
import pyttsx3
engine=pyttsx3.init()
voices=engine.getProperty("voices")
for voice in voices:
    print(voice.id)
engine.setProperty("voices",voices[0].id)
engine.say("Aryan")
engine.runAndWait()