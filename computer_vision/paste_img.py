from PIL import Image

background = Image.open("background.jpeg")
logo = Image.open("logo.png")

background.paste(logo, (50, 50))

background.save("result.jpg")