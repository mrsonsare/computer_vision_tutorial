from PIL import Image

infile = input("Enter image filename: ")
outfile = infile.rsplit(".", 1)[0] + ".jpg"

with Image.open(infile) as im:
    im.convert("RGB").save(outfile, "JPEG")

print("Saved as", outfile)