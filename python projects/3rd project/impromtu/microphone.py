'''
1️⃣ INPUT
   Candidate
      ↓

2️⃣ CHALLENGE
   Random Topic
      ↓

3️⃣ TIMER
   15 sec Think
   60 sec Speak
      ↓

4️⃣ AUDIO
   sounddevice
   SciPy
      ↓

5️⃣ TEXT
   SpeechRecognition
      ↓

6️⃣ ANALYSIS
   Vocabulary
   Grammar
   Fluency
   Content
      ↓

7️⃣ RESULT
   Score
   Feedback
   SQLitefrom scipy.io.wavfile import write
'''
from scipy.io.wavfile import write

import sounddevice as sd
duration = 20
sample_rate = 44100

print("🎤 Recording started...")
print("Speak for 10 seconds...")

recording = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype="int16"
)

sd.wait()

write("test.wav", sample_rate, recording)

print("✅ Recording finished!")
print("Audio saved as test.wav")