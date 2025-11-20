#!/usr/bin/env python3

with open('chall.bin', 'rb') as f:
    data = f.read()

header_len = 33
raw_data = data[header_len:]

with open('raw_data.bin', 'wb') as f:
    f.write(raw_data)

print("Extracted raw data to raw_data.bin")
