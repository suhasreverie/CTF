#!/usr/bin/env python3

def apply_boustrophedon(data, width):
    """Apply boustrophedon reading pattern"""
    result = bytearray()
    for i in range(0, len(data), width):
        row = data[i:i+width]
        row_num = i // width
        
        if row_num % 2 == 0:  # Even rows: left to right
            result.extend(row)
        else:  # Odd rows: right to left
            result.extend(reversed(row))
    
    return bytes(result)

# Read file
with open('chall.bin', 'rb') as f:
    data = f.read()

print(f"File size: {len(data)} bytes\n")

# Try different approaches
approaches = [
    ('Full file', data, [100, 128, 200, 256]),
    ('Skip 8 bytes (PNG sig)', data[8:], [100, 128, 200, 256]),
    ('Skip 33 bytes (header)', data[33:], [100, 128, 200, 256]),
]

for approach_name, test_data, widths in approaches:
    print(f"{'='*60}")
    print(f"Testing: {approach_name} ({len(test_data)} bytes)")
    print(f"{'='*60}")
    
    for width in widths:
        transformed = apply_boustrophedon(test_data, width)
        text = transformed.decode('ascii', errors='ignore')
        
        if '0x1337' in text or 'flag' in text.lower():
            print(f"\n🚩 FOUND with width {width}!")
            start = text.find('0x1337')
            if start != -1:
                flag_section = text[start:start+100]
                end = flag_section.find('}') + 1
                print(f"FLAG: {flag_section[:end]}")
                break
        
        # Show sample
        printable = ''.join(c for c in text[:150] if 32 <= ord(c) <= 126)
        if len(printable) > 15 and width == 100:
            print(f"  Width {width} sample: {printable[:80]}")
    else:
        continue
    break
