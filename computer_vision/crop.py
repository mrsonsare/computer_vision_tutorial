from PIL import Image

im = Image.open("empire.jpg")

cropped = im.crop((200, 50, 1000, 600))
cropped.save("cropped.jpg")