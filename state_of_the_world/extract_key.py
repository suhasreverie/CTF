#!/usr/bin/env python3
import subprocess
import string
import itertools

# The program expects 32 bytes
KEY_LENGTH = 32

# Try to find key in the binary's data section
print("[*] Extracting potential keys from binary...")

# Method 1: Search for 32-character sequences in the binary
with open('challenge(3)', 'rb') as f:
    data = f.read()
    
# Look for 32-byte sequences that might be the key
charset = b' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~'

print("\n[*] Looking for 32-character sequences in binary...")
for i in range(len(data) - 32):
    chunk = data[i:i+32]
    # Check if it's all printable ASCII
    if all(32 <= b <= 126 for b in chunk):
        try:
            decoded = chunk.decode('ascii')
            if len(decoded) == 32:
                print(f"\n[+] Found potential 32-char key: {decoded}")
                # Test it
                result = subprocess.run(
                    ['./challenge(3)'],
                    input=decoded + '\n',
                    capture_output=True,
                    text=True,
                    timeout=2
                )
                if 'Correct' in result.stdout or 'Correct' in result.stderr:
                    print(f"[!!!] KEY FOUND: {decoded}")
                    print(f"[!!!] Output: {result.stdout}")
                    break
        except:
            pass

print("\n[*] Done!")
