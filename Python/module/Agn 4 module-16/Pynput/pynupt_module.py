'''
pynput is a Python library used to control and monitor the keyboard and mouse.

Keyboard
Used to work with keyboard keys.

Mouse
Used to work with mouse movement and clicks.
'''
from Pynput import keyboard
# keyboard.Listener() # -->A Listener is used to detect keyboard actions.
def on_press(key):
    print("Key pressed:", key)

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()

# on_press() --> on_press() is a function that runs when a key is pressed.


