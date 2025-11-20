#!/usr/bin/env python3
import zlib
import numpy as np

width = 100
height = 88
boustro_width = 256

with open('chall.bin', 'rb') as f:
    data = f.read()

header_len = 33
compressed_data = data[header_len:]

# Apply Boustrophedon to the compressed data
result_data = []
padding = len(compressed_data) % boustro_width
if padding != 0:
    compressed_data += b'\x00' * (boustro_width - padding)

num_rows = len(compressed_data) // boustro_width
for i in range(num_rows):
    row = compressed_data[i*boustro_width : (i+1)*boustro_width]
    if i % 2 == 1: # Odd rows
        row = row[::-1]
    result_data.append(row)
boustro_compressed = b''.join(result_data)

decompressed_data = None
try:
    decompressed_data = zlib.decompress(boustro_compressed, -zlib.MAX_WBITS)
    print("Raw deflate decompression successful!")
except zlib.error as e:
    print(f"Raw deflate decompression failed: {e}")
    try:
        decompressed_data = zlib.decompress(boustro_compressed)
        print("Zlib decompression successful!")
    except zlib.error as e2:
        print(f"Zlib decompression also failed: {e2}")
        exit()

if decompressed_data:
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
