#!/usr/bin/env python3
from PIL import Image
import struct

img = Image.open('cipher.png')
width, height = img.size
img_data = img.tobytes()

print(f"Image: {width}x{height}, Total bytes: {len(img_data)}")

# "24-bit encryption" - try XOR with 3-byte (24-bit) key
# Brute force all 2^24 keys and look for flag

def xor_decrypt(data, key_bytes):
    """XOR decrypt with repeating key"""
    result = bytearray()
    key_len = len(key_bytes)
    for i, byte in enumerate(data):
        result.append(byte ^ key_bytes[i % key_len])
    return bytes(result)

print("\nBrute forcing 24-bit XOR keys...")
print("Looking for '0x1337' in decrypted image...")

for key_int in range(2**24):
    if key_int % 500000 == 0:
        print(f"Progress: {key_int:,}/{2**24:,} ({100*key_int/2**24:.1f}%)")
    
    # Convert to 3 bytes (24 bits)
    key_bytes = struct.pack('>I', key_int)[1:]  # Skip first byte, keep 3
    
    # Decrypt
    decrypted = xor_decrypt(img_data, key_bytes)
    
    # Check if contains flag
    if b'0x1337' in decrypted:
        print(f"\n🚩 FOUND! Key: {key_bytes.hex()}")
        
        # Find flag
        idx = decrypted.find(b'0x1337')
        end = decrypted.find(b'}', idx)
        if end != -1:
            flag = decrypted[idx:end+1].decode('ascii', errors='ignore')
            print(f"FLAG: {flag}")
            
            # Save decrypted image
            try:
                dec_img = Image.frombytes('RGB', (width, height), decrypted)
                dec_img.save('decrypted.png')
                print("Saved decrypted image to decrypted.png")
            except:
                pass
            
            exit(0)

print("\n❌ Flag not found with XOR brute force")
print("Trying alternate DNA approach...")

# Alternative: The "152" might mean take every Nth nucleotide
# Or the first 152 pixels contain the flag
