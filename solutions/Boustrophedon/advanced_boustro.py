#!/usr/bin/env python3
import struct

# Read the file
with open('chall.bin', 'rb') as f:
    data = f.read()

print(f"File size: {len(data)} bytes")
print(f"First 50 bytes (hex): {data[:50].hex()}")

# Check PNG signature
png_sig = b'\x89PNG\r\n\x1a\n'
if data.startswith(png_sig):
    print("Valid PNG signature found")
    
    # Parse PNG chunks manually
    offset = 8  # Skip signature
    chunks = []
    
    while offset < len(data) - 12:
        try:
            # Read chunk length and type
            chunk_len = struct.unpack('>I', data[offset:offset+4])[0]
            chunk_type = data[offset+4:offset+8].decode('ascii', errors='ignore')
            
            print(f"Chunk at {offset}: {chunk_type} ({chunk_len} bytes)")
            
            chunks.append({
                'type': chunk_type,
                'data': data[offset+8:offset+8+chunk_len],
                'length': chunk_len
            })
            
            offset += 12 + chunk_len  # length + type + data + CRC
        except:
            print(f"Error parsing at offset {offset}")
            break
    
    # Extract all data chunks
    all_data = b''
    for chunk in chunks:
        if chunk['type'] in ['IDAT', 'iDat', 'idat']:  # Sometimes case varies
            all_data += chunk['data']
    
    print(f"\nTotal extracted data: {len(all_data)} bytes")
    
    # Try different decompression methods
    import zlib
    
    for method_name, decompress_func in [
        ("Standard zlib", lambda d: zlib.decompress(d)),
        ("Raw deflate", lambda d: zlib.decompress(d, -zlib.MAX_WBITS)),
        ("Zlib with wbits=15", lambda d: zlib.decompress(d, 15)),
    ]:
        try:
            decompressed = decompress_func(all_data)
            print(f"\n{method_name} SUCCESS: {len(decompressed)} bytes")
            
            # Save decompressed data
            filename = f"decompressed_{method_name.replace(' ', '_')}.bin"
            with open(filename, 'wb') as f:
                f.write(decompressed)
            
            # Try to find flag patterns
            if b'0x1337' in decompressed:
                print(f"FLAG FOUND: {decompressed[decompressed.find(b'0x1337'):decompressed.find(b'0x1337')+50]}")
            
            # Apply Boustrophedon to decompressed data
            print(f"Applying Boustrophedon transformations...")
            for width in [16, 32, 64, 100, 128, 256]:
                result = apply_boustrophedon(decompressed, width)
                
                # Check for flag
                try:
                    text = result.decode('ascii', errors='ignore')
                    if '0x1337' in text or 'flag' in text.lower():
                        print(f"WIDTH {width} FOUND FLAG: {text[:100]}")
                except:
                    pass
            
        except Exception as e:
            print(f"{method_name} failed: {e}")

def apply_boustrophedon(data, width):
    """Apply boustrophedon pattern"""
    result = bytearray()
    
    for row_start in range(0, len(data), width):
        row = data[row_start:row_start + width]
        row_num = row_start // width
        
        if row_num % 2 == 0:  # Even rows: left to right
            result.extend(row)
        else:  # Odd rows: right to left
            result.extend(reversed(row))
    
    return bytes(result)

if __name__ == "__main__":
    pass
