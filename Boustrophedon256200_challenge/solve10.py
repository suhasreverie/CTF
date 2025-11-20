#!/usr/bin/env python3
import os

print("Script starting...")

def apply_boustrophedon(data, width):
    """Apply boustrophedon pattern to data"""
    result = []
    
    # Pad data to be a multiple of width
    if len(data) % width != 0:
        data += b'\x00' * (width - (len(data) % width))

    for i in range(0, len(data), width):
        row = data[i:i+width]
        row_num = i // width
        
        if row_num % 2 == 0:  # Even rows: left to right
            result.extend(row)
        else:  # Odd rows: right to left
            result.extend(reversed(row))
    
    return bytes(result)

def apply_xor(data, key):
    decoded_data = b''
    for i in range(len(data)):
        decoded_data += bytes([data[i] ^ key[i % len(key)]])
    return decoded_data

def try_decode_methods(data, filename):
    """Try multiple decoding methods on boustrophedon result"""
    print(f"\nTrying decode methods on {filename}:")
    found_flag = False
    
    # Method 1: Direct ASCII
    try:
        text = data.decode('ascii')
        if 'flag' in text.lower() or '0x1337' in text:
            print(f"ASCII decode found flag: {text}")
            found_flag = True
        else:
            print(f"ASCII text (first 100 chars): {text[:100]}")
    except UnicodeDecodeError as e:
        print(f"Could not decode as ASCII: {e}")
        pass
    
    # Method 2: Hex to ASCII
    try:
        hex_str = data.hex()
        # Convert pairs of hex to chars
        hex_text = ''.join(chr(int(hex_str[i:i+2], 16)) for i in range(0, len(hex_str)-1, 2) 
                          if 32 <= int(hex_str[i:i+2], 16) <= 126)
        if 'flag' in hex_text.lower() or '0x1337' in hex_text:
            print(f"Hex decode found flag: {hex_text}")
            found_flag = True
        else:
            print(f"Hex text (first 100 chars): {hex_text[:100]}")
    except Exception as e:
        print(f"Hex decode failed: {e}")
        pass
    
    # Method 3: Look for patterns
    if b'0x1337' in data:
        print(f"Found 0x1337 in raw data!")
        flag_start = data.find(b'0x1337')
        flag_data = data[flag_start:flag_start+50]
        print(f"Flag area: {flag_data}")
        found_flag = True

    if not found_flag:
        print("No flag found with these methods.")

# Try on different files that might exist
files_to_try = ['raw_data.bin']
key = bytes(range(256))

print(f"Files to try: {files_to_try}")

for filename in files_to_try:
    print(f"Checking for file: {filename}")
    if os.path.exists(filename):
        print(f"\n{'='*50}")
        print(f"Processing {filename}")
        
        with open(filename, 'rb') as f:
            data = f.read()
        
        print(f"File size: {len(data)} bytes")
        
        # Try different widths
        widths_to_try = [16, 32, 64, 100, 128, 256, 512]
        
        for width in widths_to_try:
            if len(data) >= width:
                print(f"\nTrying boustrophedon width {width}:")
                boustro_data = apply_boustrophedon(data, width)
                
                print("--- Applying XOR after Boustrophedon ---")
                xor_data = apply_xor(boustro_data, key)
                try_decode_methods(xor_data, f"{filename}_width_{width}_xor_after")

                print("--- Applying XOR before Boustrophedon ---")
                xor_data = apply_xor(data, key)
                boustro_data = apply_boustrophedon(xor_data, width)
                try_decode_methods(boustro_data, f"{filename}_width_{width}_xor_before")


print("Script finished.")