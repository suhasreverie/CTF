#!/usr/bin/env python3
from PIL import Image

img = Image.open('cipher.png')
pixels = img.load()
width, height = img.size

print(f"Image: {width}x{height} pixels")

# Key insight: "152 DNA nucleotides in first row"
# Each pixel (3 bytes RGB) can encode DNA bases
# DNA: A=00, T=01, G=10, C=11 (2 bits per nucleotide)

# Method 1: Convert each color channel to 2-bit pairs
def pixel_to_dna(pixel):
    """Convert RGB pixel to DNA nucleotides (each byte = 4 nucleotides)"""
    r, g, b = pixel
    dna_map = {0: 'A', 1: 'T', 2: 'G', 3: 'C'}
    
    nucleotides = []
    for byte_val in [r, g, b]:
        # Each byte (8 bits) = 4 nucleotides (2 bits each)
        for shift in [6, 4, 2, 0]:
            base_idx = (byte_val >> shift) & 0b11
            nucleotides.append(dna_map[base_idx])
    
    return ''.join(nucleotides)

# Extract first row
print("\nExtracting DNA from first row...")
first_row_dna = []
for x in range(width):
    pixel = pixels[x, 0]
    dna = pixel_to_dna(pixel)
    first_row_dna.append(dna)

full_dna = ''.join(first_row_dna)
print(f"Total nucleotides in first row: {len(full_dna)}")
print(f"First 100 nucleotides: {full_dna[:100]}")

# Method 2: DNA to ASCII
# Groups of DNA can encode text (2 bits per base, 8 bits per char = 4 bases per char)
def dna_to_text(dna_sequence):
    """Convert DNA sequence to ASCII text"""
    dna_to_bits = {'A': '00', 'T': '01', 'G': '10', 'C': '11'}
    
    bits = ''.join(dna_to_bits[base] for base in dna_sequence)
    
    # Convert bits to bytes
    text = []
    for i in range(0, len(bits), 8):
        byte_bits = bits[i:i+8]
        if len(byte_bits) == 8:
            char_code = int(byte_bits, 2)
            if 32 <= char_code <= 126:  # Printable ASCII
                text.append(chr(char_code))
            else:
                text.append('.')
    
    return ''.join(text)

# Decode first row
decoded_text = dna_to_text(full_dna)
print(f"\nDecoded first row text:\n{decoded_text[:200]}")

# Check for flag
if '0x1337' in decoded_text:
    start = decoded_text.find('0x1337')
    end = decoded_text.find('}', start) + 1
    flag = decoded_text[start:end]
    print(f"\n🚩 FLAG FOUND: {flag}")
else:
    # Try entire image
    print("\nTrying entire image...")
    all_dna = []
    for y in range(height):
        for x in range(width):
            pixel = pixels[x, y]
            all_dna.append(pixel_to_dna(pixel))
    
    full_image_dna = ''.join(all_dna)
    full_text = dna_to_text(full_image_dna)
    
    # Save to file for inspection
    with open('decoded_output.txt', 'w') as f:
        f.write(full_text)
    
    print(f"Total decoded length: {len(full_text)} characters")
    print("Saved to decoded_output.txt")
    
    # Search for flag patterns
    if '0x1337' in full_text:
        start = full_text.find('0x1337')
        end = full_text.find('}', start) + 1
        print(f"\n🚩 FLAG: {full_text[start:end]}")
    else:
        # Show sample
        print(f"\nFirst 500 chars:\n{full_text[:500]}")
