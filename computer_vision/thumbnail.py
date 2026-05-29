import os, sys
from PIL import Image

size = (128, 128)

for infile in sys.argv[1:]:
    outfile = os.path.splitext(infile)[0] + "_thumb.jpg"

    try:
        with Image.open(infile) as im:
            im.thumbnail(size)
            im.convert("RGB").save(outfile, "JPEG")

        print("Created:", outfile)

    except OSError:
        print("Cannot create thumbnail for", infile)