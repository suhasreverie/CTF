#!/usr/bin/env python3

key = bytes(range(256))

with open('chall.bin', 'rb') as f:
    data = f.read()

header_len = 33
encoded_data = data[header_len:]

decoded_data = b''
for i in range(len(encoded_data)):
    decoded_data += bytes([encoded_data[i] ^ key[i % len(key)]])

# Now, let's assume the decoded data is a zlib stream and try to decompress it
import zlib

decompressed_data = None
try:
    decompressed_data = zlib.decompress(decoded_data, -zlib.MAX_WBITS)
    print("Raw deflate decompression successful!")
except zlib.error as e:
    print(f"Raw deflate decompression failed: {e}")
    try:
        decompressed_data = zlib.decompress(decoded_data)
        print("Zlib decompression successful!")
    except zlib.error as e2:
        print(f"Zlib decompression also failed: {e2}")

if decompressed_data:
    # Now we have the pixel data, let's apply boustrophedon
    import numpy as np
    width = 100
    height = 88
    expected_size = width * height
    if len(decompressed_data) < expected_size:
        decompressed_data += b'\x00' * (expected_size - len(decompressed_data))
    decompressed_data = decompressed_data[:expected_size]

    pixels = np.frombuffer(decompressed_data, dtype=np.uint8).reshape((height, width))

    result_data = []
    for row in range(height):
        if row % 2 == 0:
            row_data = pixels[row]
        else:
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
    except UnicodeDecodeError:
        print("Could not decode as ASCII. Here is the raw data:")
        print(result_bytes)
