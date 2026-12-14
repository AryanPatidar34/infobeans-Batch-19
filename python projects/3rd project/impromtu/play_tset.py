import sounddevice as sd
from scipy.io.wavfile import read
import numpy as np

sample_rate, audio = read("test.wav")

# Increase volume
audio = audio.astype(np.float32)
audio = audio * 2

# Prevent distortion
audio = np.clip(audio, -32768,20000)
sd.play(audio, sample_rate)
sd.wait()
print("✅ Playback finished")