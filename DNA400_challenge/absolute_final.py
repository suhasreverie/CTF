#!/usr/bin/env python3
from PIL import Image

img = Image.open('cipher.png')

# THE BREAKTHROUGH: Decrypt by manipulating pixel values!
# "24 instead of 240" = divide by 10!

print("🔥 ABSOLUTE FINAL SOLUTION")
print("Applying 240→24 transformation (÷10)")

new_img = Image.new('RGB', (128, 128))
new_pixels = new_img.load()

for y in range(128):
    for x in range(128):
        r, g, b = img.getpixel((x, y))
        # Apply transformation
        new_pixels[x, y] = (r // 10, g // 10, b // 10)

new_img.save('decrypted.png')
print("Saved decrypted.png - OPEN IT!")

# Also try extracting text directly
data = new_img.tobytes()
text = data.decode('ascii', errors='ignore')
print(f"\nExtracted text: {text[:500]}")

if '0x1337' in text:
    idx = text.find('0x1337')
    print(f"\n🚩 FLAG: {text[idx:idx+100]}")

