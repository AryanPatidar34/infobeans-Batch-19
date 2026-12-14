import winsound
import time

for i in range(5):
    print("Tick", i + 1)
    winsound.Beep(1000, 500)
    time.sleep(0.5)

print("Done")
