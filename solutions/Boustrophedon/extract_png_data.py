#!/usr/bin/env python3

# Read the malformed PNG and extract the actual data
with open('chall.bin', 'rb') as f:
    data = f.read()

print(f"File size: {len(data)} bytes")
print(f"First 32 bytes: {data[:32].hex()}")

# Find PNG chunks (look for IDAT data chunks)
png_signature = b'\x89PNG\r\n\x1a\n'
if data.startswith(png_signature):
    print("Valid PNG signature found")
    
    # Skip PNG header and look for data chunks
    offset = 8  # Skip signature
    extracted_data = b''
    
    while offset < len(data) - 8:
        try:
            # PNG chunk format: length(4) + type(4) + data + crc(4)
            chunk_length = int.from_bytes(data[offset:offset+4], 'big')
            chunk_type = data[offset+4:offset+8]
            
            print(f"Found chunk: {chunk_type} ({chunk_length} bytes)")
            
            if chunk_type == b'IDAT':  # Image data
                chunk_data = data[offset+8:offset+8+chunk_length]
                extracted_data += chunk_data
                print(f"Extracted {len(chunk_data)} bytes from IDAT chunk")
            
            offset += 8 + chunk_length + 4  # Move to next chunk
        except:
            break
    
    print(f"Total extracted data: {len(extracted_data)} bytes")
    
    # Save extracted data for further processing
    if extracted_data:
        with open('extracted_data.bin', 'wb') as f:
            f.write(extracted_data)
    
    # Try to decompress the IDAT data
    import zlib
    try:
        decompressed = zlib.decompress(extracted_data)
        print(f"Decompressed successfully: {len(decompressed)} bytes")
        with open('decompressed_data.bin', 'wb') as f:
            f.write(decompressed)
    except Exception as e:
        print(f"Decompression failed: {e}")
        # Try different approaches
        try:
            decompressed = zlib.decompress(extracted_data, -zlib.MAX_WBITS)
            print(f"Decompressed with raw deflate: {len(decompressed)} bytes")
            with open('decompressed_data.bin', 'wb') as f:
                f.write(decompressed)
        except Exception as e2:
            print(f"Raw deflate also failed: {e2}")

else:
    print("No PNG signature - using raw data")
    with open('raw_data.bin', 'wb') as f:
        f.write(data[8:])  # Skip any header
