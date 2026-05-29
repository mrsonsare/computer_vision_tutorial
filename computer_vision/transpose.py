from PIL import Image

# Open image
img = Image.open("image.jpg")

# Rotate 90 degrees
img_90 = img.transpose(Image.Transpose.ROTATE_90)
img_90.save("image_90.jpg")

# Rotate 180 degrees
img_180 = img.transpose(Image.Transpose.ROTATE_180)
img_180.save("image_180.jpg")

# Rotate 270 degrees
img_270 = img.transpose(Image.Transpose.ROTATE_270)
img_270.save("image_270.jpg")

print("Images saved successfully!")