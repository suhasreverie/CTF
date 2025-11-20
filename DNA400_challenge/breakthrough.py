#!/usr/bin/env python3
from PIL import Image
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import struct

img = Image.open('cipher.png')
img_data = img.tobytes()

print("🧬 DNA CHALLENGE - OUT OF THE BOX SOLUTION")
print("="*60)

# INSIGHT 1: "152" is the key/seed!
# INSIGHT 2: "24 bits" = 3 bytes key

# Try key = 152 (as 24-bit value)
key_int = 152

# 24-bit key needs to be expanded to AES block size
# Try simple approaches first

# Method 1: Use 152 as 3-byte repeating XOR key
key_bytes = struct.pack('>I', key_int)[1:]  # 3 bytes
print(f"Trying key from 152: {key_bytes.hex()}")

def xor_decrypt(data, key):
    result = bytearray()
    for i, byte in enumerate(data):
        result.append(byte ^ key[i % len(key)])
    return bytes(result)

decrypted = xor_decrypt(img_data, key_bytes)

# Check for flag
if b'0x1337' in decrypted:
    print("🚩 FOUND WITH XOR!")
    idx = decrypted.find(b'0x1337')
    end = decrypted.find(b'}', idx) + 1
    flag = decrypted[idx:end].decode('ascii', errors='ignore')
    print(f"FLAG: {flag}")
    exit(0)

# Method 2: "152 nucleotides" = 152*2 = 304 bits of information
# Convert first row DNA to get actual key
from PIL import Image
img = Image.open('cipher.png')
pixels = img.load()

# Extract first row and convert to DNA
dna_map = {0: 'A', 1: 'T', 2: 'G', 3: 'C'}
first_row_dna = []

for x in range(128):
    r, g, b = pixels[x, 0]
    # Take ONLY first nucleotide from each byte (2 bits)
    for byte_val in [r, g, b]:
        nuc = (byte_val >> 6) & 0b11
        first_row_dna.append(dna_map[nuc])

# Take exactly 152 nucleotides
first_row_dna = first_row_dna[:152]
dna_string = ''.join(first_row_dna)

print(f"\nFirst 152 nucleotides: {dna_string[:50]}...")

# Method 3: The KEY is IN the first row!
# Convert DNA to 24-bit key
dna_to_bits = {'A': '00', 'T': '01', 'G': '10', 'C': '11'}
key_bits = ''.join(dna_to_bits[n] for n in dna_string[:12])  # 12 nucleotides = 24 bits

key_value = int(key_bits, 2)
print(f"DNA-derived key (24-bit): {key_value} = 0x{key_value:06x}")

# Try XOR with this key
key_bytes_dna = struct.pack('>I', key_value)[1:]
decrypted2 = xor_decrypt(img_data, key_bytes_dna)

if b'0x1337' in decrypted2:
    print("🚩 FOUND WITH DNA KEY!")
    idx = decrypted2.find(b'0x1337')
    end = decrypted2.find(b'}', idx) + 1
    flag = decrypted2[idx:end].decode('ascii', errors='ignore')
    print(f"FLAG: {flag}")
    exit(0)

# Method 4: Try ALL possible rotations/samplings of the 152
print("\nTrying different interpretations of '152'...")

# Maybe the first 152 PIXELS (not all 128x128)
first_152_pixels = []
for i in range(152):
    x = i % 128
    y = i // 128
    first_152_pixels.extend(pixels[x, y])

first_152_data = bytes(first_152_pixels)

if b'0x1337' in first_152_data:
    print("🚩 FLAG IN FIRST 152 PIXELS!")
    text = first_152_data.decode('ascii', errors='ignore')
    print(text)

print("\n❌ Need more creative thinking...")
