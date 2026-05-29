from PIL import Image

filename = input("Enter image filename: ")
img = Image.open(filename)

# Create rotated versions
img_90 = img.transpose(Image.Transpose.ROTATE_90)
img_180 = img.transpose(Image.Transpose.ROTATE_180)
img_270 = img.transpose(Image.Transpose.ROTATE_270)

# Save rotated images
img_90.save("rotated_hopper_90.jpg")
img_180.save("rotated_hopper_180.jpg")
img_270.save("rotated_hopper_270.jpg")

# Create list of frames for GIF
frames = [
    img,
    img_90,
    img_180,
    img_270
]

# Save animated GIF
frames[0].save(
    "animated_hopper.gif",
    save_all=True,
    append_images=frames[1:],
    duration=500,  # 500 ms per frame
    loop=0         # infinite loop
)

print("Created:")
print("rotated_hopper_90.jpg")
print("rotated_hopper_180.jpg")
print("rotated_hopper_270.jpg")
print("animated_hopper.gif")