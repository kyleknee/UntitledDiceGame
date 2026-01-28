from PIL import Image
import os

#TODO: Clean non_playable

directory = "../assets/sticker_sprites/sticker_inv_sprites"  # path to your images folder


for filename in os.listdir(directory):
    if filename.lower().endswith(".png"):
        path = os.path.join(directory, filename)
        with Image.open(path) as img:
            # Remove all metadata by creating a clean copy
            data = list(img.getdata())
            clean_img = Image.new(img.mode, img.size)
            clean_img.putdata(data)
            # Overwrite the file (no ICC profile, no EXIF, no text chunks)
            clean_img.save(path, "PNG")
            print(f"Stripped metadata from: {filename}")

print("✅ All PNGs cleaned.")
