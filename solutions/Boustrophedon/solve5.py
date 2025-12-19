#!/usr/bin/env python3

chunk_size = 256

with open('chall.bin', 'rb') as f:
    data = f.read()

result_data = []
for i in range(0, len(data), chunk_size):
    chunk = data[i:i+chunk_size]
    if (i // chunk_size) % 2 == 1:
        chunk = chunk[::-1]
    result_data.append(chunk)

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
