#!/usr/bin/env python3
from PIL import Image
import itertools

# Load the encrypted image
img = Image.open('cipher.png')
pixels = img.load()
width, height = img.size

print(f"Image size: {width}x{height}")
print(f"First row should have 152 DNA nucleotides")

# DNA encoding: A, T, G, C (4 bases = 2 bits each)
# 24-bit key = only 2^24 = 16,777,216 possibilities (VERY weak!)

# Extract first row
first_row = []
for x in range(width):
    pixel = pixels[x, 0]
    first_row.append(pixel)

print(f"\nFirst 10 pixels of first row: {first_row[:10]}")

# The encryption used 24 bits instead of 240
# Try XOR with 24-bit keys
print("\nBrute forcing 24-bit XOR key...")

for key in range(2**24):
    if key % 1000000 == 0:
        print(f"Progress: {key}/{2**24}")
    
    # Try decrypting with this key
    # Apply XOR to image data
    # Check if result contains "0x1337" or looks like valid image
    
    # This is a placeholder - need actual image data format
    pass

# Alternative: DNA decoding
# If image pixels encode DNA, convert to ATGC then to text
dna_map = {0: 'A', 1: 'T', 2: 'G', 3: 'C'}

# Try different mappings
print("\nTrying DNA decoding...")
