#!/usr/bin/env python3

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

# Try MANY more widths and data offsets
offsets = [0, 8, 21, 33, 41, 50]  # Different starting points
widths = list(range(50, 300, 10)) + [256]  # Focus around 256

for offset in offsets:
    test_data = data[offset:]
    print(f"\n{'='*70}")
    print(f"Offset {offset} bytes (size: {len(test_data)})")
    print(f"{'='*70}")
    
    for width in widths:
        if len(test_data) < width:
            continue
            
        transformed = apply_boustrophedon(test_data, width)
        text = transformed.decode('ascii', errors='ignore')
        
        # Look for flag
        if '0x1337{' in text:
            print(f"\n🚩 FLAG FOUND! Offset={offset}, Width={width}")
            start = text.find('0x1337{')
            end = text.find('}', start) + 1
            flag = text[start:end]
            print(f"FLAG: {flag}\n")
            exit(0)
        
        # Look for partial patterns
        if 'flag' in text.lower() or '0x' in text:
            print(f"  Width {width}: Found partial pattern")
            sample = text[max(0, text.find('0x')-20):text.find('0x')+80] if '0x' in text else text[:100]
            printable = ''.join(c for c in sample if 32 <= ord(c) <= 126)
            print(f"    Sample: {printable[:100]}")

print("\n❌ No flag found with tested parameters")
