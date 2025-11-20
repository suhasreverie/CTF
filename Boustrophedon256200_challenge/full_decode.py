#!/usr/bin/env python3
import string

def apply_boustrophedon(data, width):
    result = bytearray()
    for i in range(0, len(data), width):
        row = data[i:i+width]
        row_num = i // width
        if row_num % 2 == 0:
            result.extend(row)
        else:
            result.extend(reversed(row))
    return bytes(result)

with open('chall.bin', 'rb') as f:
    data = f.read()

print("Trying comprehensive approaches...\n")

# Approach 1: Try width 256 with XOR
print("="*70)
print("Approach 1: Boustrophedon + XOR")
print("="*70)

for offset in [0, 8, 33]:
    test_data = data[offset:]
    transformed = apply_boustrophedon(test_data, 256)
    
    # Try XOR with different keys
    for xor_key in range(256):
        xored = bytes(b ^ xor_key for b in transformed)
        text = xored.decode('ascii', errors='ignore')
        
        if '0x1337{' in text:
            print(f"🚩 FOUND! Offset={offset}, XOR key={xor_key}")
            start = text.find('0x1337{')
            end = text.find('}', start) + 1
            print(f"FLAG: {text[start:end]}")
            exit(0)

# Approach 2: Try reading it as hex-encoded text
print("\n" + "="*70)
print("Approach 2: Boustrophedon then hex decode")
print("="*70)

for width in [100, 128, 200, 256]:
    transformed = apply_boustrophedon(data, width)
    hex_str = transformed.hex()
    
    # Try to find hex-encoded flag
    if '3078313333377b' in hex_str:  # "0x1337{" in hex
        print(f"Found hex pattern with width {width}!")
        idx = hex_str.find('3078313333377b')
        flag_hex = hex_str[idx:idx+200]
        try:
            flag = bytes.fromhex(flag_hex).decode('ascii')
            print(f"FLAG: {flag[:flag.find('}')+1]}")
            exit(0)
        except:
            pass

# Approach 3: Look for ROT13 or other simple ciphers
print("\n" + "="*70)
print("Approach 3: Boustrophedon + ROT13")
print("="*70)

def rot13(text):
    result = []
    for char in text:
        if 'a' <= char <= 'z':
            result.append(chr((ord(char) - ord('a') + 13) % 26 + ord('a')))
        elif 'A' <= char <= 'Z':
            result.append(chr((ord(char) - ord('A') + 13) % 26 + ord('A')))
        else:
            result.append(char)
    return ''.join(result)

for width in [100, 256]:
    transformed = apply_boustrophedon(data, width)
    text = transformed.decode('ascii', errors='ignore')
    rotated = rot13(text)
    
    if '0k1337{' in rotated or '0x1337{' in rotated:
        print(f"Found with ROT13, width {width}!")
        print(f"FLAG: {rotated}")
        exit(0)

# Approach 4: Just dump everything and look manually
print("\n" + "="*70)
print("Approach 4: Raw output dump (width 256)")
print("="*70)

transformed = apply_boustrophedon(data[33:], 256)
text = transformed.decode('ascii', errors='ignore')
printable = ''.join(c for c in text if c in string.printable)

print(f"First 500 printable chars:")
print(printable[:500])

if printable:
    with open('boustro_output.txt', 'w') as f:
        f.write(printable)
    print("\nFull output saved to 'boustro_output.txt'")

print("\n❌ No automatic detection worked. Check boustro_output.txt manually!")
