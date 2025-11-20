#!/usr/bin/env python3
import numpy as np

width = 100
height = 88

with open('chall.bin', 'rb') as f:
    data = f.read()

# Try to remove PNG header
if data.startswith(b'\x89PNG\r\n\x1a\n'):
    # IHDR is 25 bytes long, starting at offset 8
    # Header (8) + IHDR chunk (12) + IHDR data (13) = 33
    # Let's just skip a fixed number of bytes to get to the data
    # This is a guess.
    data = data[33:]

# Pad the data if it's not the right size
expected_size = width * height
if len(data) < expected_size:
    data += b'\x00' * (expected_size - len(data))
data = data[:expected_size]

pixels = np.frombuffer(data, dtype=np.uint8).reshape((height, width))

result_data = []
for row in range(height):
    if row % 2 == 0:  # Even rows: left to right
        row_data = pixels[row]
    else:  # Odd rows: right to left (reverse)
        row_data = pixels[row][::-1]
    result_data.extend(row_data)

result_bytes = bytes(result_data)

# Search for the flag
try:
    text_result = result_bytes.decode('ascii')
    if "0x1337" in text_result:
        print("Flag found!")
        import re
        flags = re.findall(r'0x1337[^}]+', text_result)
        for flag in flags:
            print(f"Flag: {flag}")
    else:
        print("Flag not found in ASCII decoded data.")
        # print(text_result)
except UnicodeDecodeError:
    print("Could not decode as ASCII. Here is the raw data:")
    print(result_bytes)
