#!/usr/bin/env python3
from PIL import Image

img = Image.open('cipher.png')
pixels = img.load()

print("🧬 FINAL DNA ATTEMPT - 3 STRATEGIES")

# STRATEGY 1: LSB STEGANOGRAPHY
# Flag hidden in LEAST significant bits of pixels
print("\n1️⃣ TRYING LSB EXTRACTION...")
lsb_data = []
for y in range(128):
    for x in range(128):
        r, g, b = pixels[x, y]
        lsb_data.append(r & 1)
        lsb_data.append(g & 1)
        lsb_data.append(b & 1)

# Convert bits to bytes
lsb_bytes = bytearray()
for i in range(0, len(lsb_data), 8):
    byte = 0
    for j in range(8):
        if i+j < len(lsb_data):
            byte = (byte << 1) | lsb_data[i+j]
    lsb_bytes.append(byte)

lsb_text = lsb_bytes.decode('ascii', errors='ignore')
if '0x1337' in lsb_text:
    idx = lsb_text.find('0x1337')
    print(f"🚩 LSB FLAG: {lsb_text[idx:idx+100]}")
    exit(0)

# STRATEGY 2: ALPHA CHANNEL (if present)
print("\n2️⃣ CHECKING ALPHA CHANNEL...")
if img.mode == 'RGBA':
    alpha_text = ''.join(chr(pixels[x,y][3]) for y in range(128) for x in range(128) if 32 <= pixels[x,y][3] <= 126)
    if '0x1337' in alpha_text:
        print(f"🚩 ALPHA FLAG: {alpha_text}")
        exit(0)

# STRATEGY 3: RGB DIFF ENCODING
print("\n3️⃣ TRYING RGB DIFFERENCES...")
diffs = []
for y in range(127):
    for x in range(127):
        r1, g1, b1 = pixels[x, y]
        r2, g2, b2 = pixels[x+1, y]
        diff = abs(r1-r2) + abs(g1-g2) + abs(b1-b2)
        if diff < 128:
            diffs.append(diff)

diff_text = ''.join(chr(d) for d in diffs if 32 <= d <= 126)
if '0x1337' in diff_text:
    print(f"🚩 DIFF FLAG: {diff_text}")
    exit(0)

# STRATEGY 4: METADATA
print("\n4️⃣ CHECKING IMAGE METADATA...")
info = img.info
print(f"Metadata: {info}")
for key, value in info.items():
    if '0x1337' in str(value):
        print(f"🚩 METADATA FLAG: {value}")
        exit(0)

# STRATEGY 5: FIRST 152 BYTES RAW
print("\n5️⃣ FIRST 152 BYTES AS TEXT...")
raw_data = img.tobytes()[:152]
raw_text = raw_data.decode('ascii', errors='ignore')
print(f"First 152 bytes: {raw_text}")

print("\n🔍 Check output above for partial flag!")

