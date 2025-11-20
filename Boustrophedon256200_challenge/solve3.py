#!/usr/bin/env python3
import zlib
import numpy as np

width = 100
height = 88

with open('chall.bin', 'rb') as f:
    data = f.read()

# PNG signature (8 bytes) + IHDR chunk (25 bytes)
header_len = 33

# The data after the IHDR chunk is likely a zlib stream
# It might be inside a custom chunk, so let's find where the actual data starts
# Looking at the hexdump, there is no IDAT chunk.
# Let's just try to decompress the data after the IHDR.

compressed_data = data[header_len:]

try:
    decompressed_data = zlib.decompress(compressed_data)
except zlib.error as e:
    print(f"Zlib decompression failed: {e}")
    # Let's try to find a zlib stream within the file
    # A zlib stream starts with 0x78
    for i in range(len(data)):
        if data[i] == 0x78:
            try:
                decompressed_data = zlib.decompress(data[i:])
                print(f"Found zlib stream at offset {i}")
                break
            except zlib.error:
                continue
    else:
        print("No valid zlib stream found")
        exit()


expected_size = width * height
if len(decompressed_data) < expected_size:
    decompressed_data += b'\x00' * (expected_size - len(decompressed_data))
decompressed_data = decompressed_data[:expected_size]

pixels = np.frombuffer(decompressed_data, dtype=np.uint8).reshape((height, width))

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
        flags = re.findall(r'0x1337\{[^}]+\}', text_result)
        for flag in flags:
            print(f"Flag: {flag}")
    else:
        print("Flag not found in ASCII decoded data.")
        # print(text_result)
except UnicodeDecodeError:
    print("Could not decode as ASCII. Here is the raw data:")
    print(result_bytes)
