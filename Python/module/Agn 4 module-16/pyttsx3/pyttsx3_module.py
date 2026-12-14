''''
What is pyttsx3?

pyttsx3 is a Python text-to-speech library that converts text into spoken audio.
It can control speech rate, volume, and voice, and it works with the voices available on the user's system.
 '''
import pyttsx3
engine = pyttsx3.init()      
engine.say("Hello Aryan")
engine.runAndWait()
'''
pyttsx3.init()
      ↓
Creates speech engine
      ↓
engine
      ↓
Now we can control speech'''
#runAndWait() starts processing the speech queue and waits until the speech is completed.


# engine.setProperty()-->is used to change the settings of the speech engine.
# 1.change speech speed
import pyttsx3
engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.say("Hello, welcome to Python")
engine.runAndWait()


# 2.change volume
import pyttsx3
engine = pyttsx3.init()
engine.setProperty("rate", 150)
engine.say("Hello, welcome to Python")
engine.runAndWait()

# 5. change voice
import pyttsx3

engine = pyttsx3.init()

engine.setProperty("volume", 1.0)

engine.say("This is my voice")
engine.runAndWait()
'''
what's happening ?
getProperty("voices")
        ↓
Get available voices
        ↓
voices[0]
        ↓
Select first voice
        ↓
setProperty("voice", ...)
        ↓
Engine uses selected voice
'''

# 6. engine.getProperty()-->is used to read/get the current setting of the speech engine.
volume = engine.getProperty("volume")
print(volume)

voices = engine.getProperty("voices")
print(voices)

'''
Difference between setProperty() and getProperty()

This is very important:

setProperty()
     ↓
CHANGE a setting

getProperty()
     ↓
GET/READ a setting
'''

# 7. engine.stop()-> stop the current speech
import pyttsx3

engine = pyttsx3.init()
engine.say("This is a very long sentence that is being spoken.")
engine.runAndWait()
engine.stop()
'''
For example, a GUI application may have:

+----------------------+
| Voice Assistant      |
|                      |
| 🔊 Speaking...       |
|                      |
| [ Stop ]             |
+----------------------+

When the user clicks Stop, the program can call:

engine.stop()
'''

# engine.save_to_file()-->nstead of speaking the text directly, it can save the speech to an audio file.
import pyttsx3

engine = pyttsx3.init()

engine.save_to_file(
    "Hello, welcome to Python",
    "hello.mp3"
)
engine.runAndWait()


'''
import pyttsx3

# 1. Create engine
engine = pyttsx3.init()

# 2. Set speaking speed
engine.setProperty("rate", 150)

# 3. Set volume
engine.setProperty("volume", 1.0)

# 4. Get available voices
voices = engine.getProperty("voices")

# 5. Select a voice
if voices:
    engine.setProperty("voice", voices[0].id)

# 6. Take user input
text = input("Enter something: ")

# 7. Add text to speech queue
engine.say(text)

# 8. Speak
engine.runAndWait()'''



#IMPORTANT METHODS 
'''
Method	                What it does	                                 Example
pyttsx3.init()	      Creates speech engine	                    engine = pyttsx3.init()
say()	              Adds text to speak	                        engine.say("Hello")
runAndWait()	      Processes speech queue	                    engine.runAndWait()
setProperty()	      Changes setting	                            engine.setProperty("rate", 150)
getProperty()	      Gets setting	                                engine.getProperty("rate")
stop()	              Stops speech	                                engine.stop()
save_to_file()	      Saves generated speech to a file           	engine_to_save_file '''

