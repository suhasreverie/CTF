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
    original_data = f.read()

# Try reconstructing as a valid PNG image
print("Attempting to reconstruct PNG image...")

# The IHDR chunk says image is 100x88 (0x64 x 0x58)
width = 100  # Image width
height = 88  # Image height

# Try boustrophedon on different byte widths
for byte_width in [100, 200, 256]:
    print(f"\nTrying byte width: {byte_width}")
    
    transformed = apply_boustrophedon(original_data, byte_width)
    
    # Save as PNG file
    output_file = f'reconstructed_{byte_width}.png'
    with open(output_file, 'wb') as f:
        f.write(transformed)
    
    print(f"Saved: {output_file}")
    
    # Try to open as image
    try:
        from PIL import Image
        img = Image.open(output_file)
        print(f"✓ Successfully opened as {img.size} image!")
        img.save(f'readable_{byte_width}.png')
    except Exception as e:
        print(f"✗ Cannot open as image: {str(e)[:50]}")

# Also try extracting text via OCR if we get a valid image
print("\nIf any image opened successfully, try OCR:")
print("  sudo apt install tesseract-ocr")
print("  tesseract readable_256.png output")
