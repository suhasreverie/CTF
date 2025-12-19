#!/usr/bin/env python3

width = 100

with open('chall.bin', 'rb') as f:
    data = f.read()

# Pad the data to be a multiple of width
padding = len(data) % width
if padding != 0:
    data += b'\x00' * (width - padding)

height = len(data) // width

result_data = []
for i in range(height):
    row = data[i*width : (i+1)*width]
    if i % 2 == 1: # Odd rows
        row = row[::-1]
    result_data.append(row)

result_bytes = b''.join(result_data)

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
