#!/usr/bin/env python3
import subprocess
import re

# Run strings on the binary
filename = input("Enter the challenge filename: ")

print("[*] Extracting strings from binary...")
result = subprocess.run(['strings', filename], capture_output=True, text=True)
strings_output = result.stdout

print("\n[*] Looking for potential keys, flags, or hints...")
keywords = ['0x1337', 'flag', 'key', 'encrypt', 'decrypt', 'strang', 'world', '650', 'matrix']

for keyword in keywords:
    matches = [line for line in strings_output.split('\n') if keyword.lower() in line.lower()]
    if matches:
        print(f"\n[+] Found '{keyword}':")
        for match in matches:
            print(f"    {match}")

# Look for the character set we saw
charset = "123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"
if charset in strings_output:
    print(f"\n[+] Found character set: {charset}")
    print("    This is likely used for encoding")

# Look for any base64-like strings or hex
print("\n[*] Looking for potential encrypted data...")
for line in strings_output.split('\n'):
    if len(line) > 20 and re.match(r'^[A-Za-z0-9+/=]+$', line):
        print(f"    Possible base64: {line[:50]}...")
    elif len(line) > 20 and re.match(r'^[0-9a-fA-F]+$', line):
        print(f"    Possible hex: {line[:50]}...")

print("\n[*] Analysis complete. Run the binary next!")
