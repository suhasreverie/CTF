#!/usr/bin/env python3
from PIL import Image
import numpy as np

# Open the PNG image
img = Image.open('chall.bin')
print(f"Image size: {img.size}")
print(f"Image mode: {img.mode}")

# Convert to numpy array
pixels = np.array(img)
height, width = pixels.shape[:2]

# Apply boustrophedon reading pattern
result_data = []
for row in range(height):
    if row % 2 == 0:  # Even rows: left to right
        row_data = pixels[row]
    else:  # Odd rows: right to left (reverse)
        row_data = pixels[row][::-1]
    
    result_data.extend(row_data.flatten())

# Convert pixel values to characters/text
text_result = ''.join(chr(val % 256) for val in result_data if 32 <= val % 256 <= 126)
print("Decoded text from boustrophedon pattern:")
print(text_result)

# Look for flag
if "0x1337" in text_result:
    print("\n🚩 FLAG FOUND!")
    import re
    flags = re.findall(r'0x1337{[^}]+}', text_result)
    for flag in flags:
        print(f"Flag: {flag}")
