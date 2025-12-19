#!/usr/bin/env python3

with open('chall.bin', 'rb') as f:
    content = f.read()

lines = content.split(b'\n')

result_lines = []
for i, line in enumerate(lines):
    if i % 2 == 1:  # Odd lines: right to left (reverse)
        line = line[::-1]
    result_lines.append(line)

decoded = b'\n'.join(result_lines)

try:
    text_result = decoded.decode('ascii')
    if "0x1337" in text_result:
        print("Flag found!")
        import re
        flags = re.findall(r'0x1337{[^}]+}', text_result)
        for flag in flags:
            print(f"Flag: {flag}")
    else:
        print("Flag not found in ASCII decoded data.")
        # print(text_result)
except UnicodeDecodeError:
    print("Could not decode as ASCII. Here is the raw data:")
    print(decoded)
