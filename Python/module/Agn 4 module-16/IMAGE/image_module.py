# Pillow is a Python library used to open, create, edit, resize, rotate, crop, and save images.
from PIL import image
image = Image.open("photo.jpg") #-->it opens an existing image file
'''
3. image.show()
What does it do?
It opens the image using your computer's default image viewer.
'''
from PIL import Image
image = Image.open("photo.jpg")
image.show()

from PIL import Image

# Open image
image = Image.open("laptop.jpg")

# Check size
print("Original size:", image.size)

# Resize image
resized = image.resize((500, 400))

# Save resized image
resized.save("laptop_small.jpg")

# Show image
resized.show()

'''
⭐ Important Methods
Method	What it does
Image.open()	Opens an image
image.show()	Displays image
image.save()	Saves image
image.resize()	Changes size
image.rotate()	Rotates image
image.crop()	Cuts part of image
image.convert()	Changes image mode
image.size	Gets width and height
'''
