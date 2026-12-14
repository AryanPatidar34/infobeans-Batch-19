
import winsound

import sounddevice as sd
from scipy.io.wavfile import write
import time
import msvcrt
import datetime
def time_measure():
    n=input("Enter Press : ")
    if n=="":
            print("\nPreparation time: 90 seconds")
            print("+------------------+")
            print("|      TIMER       |")
            print("+------------------+")
            print()
    


            for i in range(10):

                print(f"\rTIME REMAINING: {i}", end="", flush=True)

                time.sleep(1)

                if msvcrt.kbhit():
                    key = msvcrt.getch().decode().lower()

                    if key =="q":
                        print("\nTimer stopped")
                        return i
#print(time_measure())

def play_recording():

    print("\nPlaying your recording...")

    winsound.PlaySound(
        "audio.wav",
        winsound.SND_FILENAME
    )

    print("\nPlayback completed.")
#record_audio()
              
def record_audio():      
    duration=90
    sample_rate = 44100
    temp=input("Are you ready for speaking (yes/no): ")
    if temp=="yes":
        print("Start speaking...")
        
        recording = sd.rec(
               int(duration * sample_rate),
               samplerate=sample_rate,
               channels=1,
               dtype="int16")
    
        start=datetime.datetime.now()
        while True:

            if msvcrt.kbhit():

                key = msvcrt.getch()

                if key == b'\r':
                    sd.stop()
                    end=datetime.datetime.now()
                    break

            if datetime.datetime.now() - start >= datetime.timedelta(seconds=duration):
                sd.stop()
                end=datetime.datetime.now()
                break

            time.sleep(0.1)

        time_taken=(end-start).total_seconds()
        samples=time_taken*sample_rate
        recording=recording[:int(samples)]

        
        sd.wait()
        write("audio.wav", sample_rate, recording)
        print("Recording completed.")
        return time_taken
    else:
        print("Recording cancelled by Developer")

# print(datetime.datetime.now())
print("time_taken=",record_audio())
play_recording()
