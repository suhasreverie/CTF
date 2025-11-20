#!/usr/bin/env python3
from PIL import Image

img = Image.open('cipher.png')
pixels = img.load()

# Get first row DNA (from previous code)
dna_map = {0: 'A', 1: 'T', 2: 'G', 3: 'C'}

def pixel_to_dna(pixel):
    r, g, b = pixel
    nucleotides = []
    for byte_val in [r, g, b]:
        for shift in [6, 4, 2, 0]:
            base_idx = (byte_val >> shift) & 0b11
            nucleotides.append(dna_map[base_idx])
    return ''.join(nucleotides)

# Get first row
first_row_dna = ''.join(pixel_to_dna(pixels[x, 0]) for x in range(128))

# TAKE EVERY 10th (1536/152 ≈ 10)
sampled = first_row_dna[::10][:152]
print(f"Sampled DNA (152): {sampled}")

# Convert to text
dna_to_bits = {'A': '00', 'T': '01', 'G': '10', 'C': '11'}
bits = ''.join(dna_to_bits[base] for base in sampled)

text = ''.join(chr(int(bits[i:i+8], 2)) for i in range(0, len(bits), 8) if len(bits[i:i+8]) == 8)
print(f"FLAG: {text}")
