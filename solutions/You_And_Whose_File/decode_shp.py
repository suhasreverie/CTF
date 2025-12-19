#!/usr/bin/env python3
import shapefile

# Read the shapefile
sf = shapefile.Reader("you_and_whose_file.shp")

print(f"Number of shapes: {len(sf.shapes())}")

# Extract coordinates from all shapes
all_coords = []
for shape in sf.shapes():
    all_coords.extend(shape.points)

print(f"Total coordinate points: {len(all_coords)}")

# The coordinates might encode ASCII values
# Try converting X or Y coordinates to characters
print("\nTrying to decode coordinates as ASCII...")

# Method 1: Use X coordinates as ASCII codes
text_x = ''.join(chr(int(abs(x))) for x, y in all_coords if 32 <= int(abs(x)) <= 126)
print(f"X coords as text: {text_x[:200]}")

# Method 2: Use Y coordinates  
text_y = ''.join(chr(int(abs(y))) for x, y in all_coords if 32 <= int(abs(y)) <= 126)
print(f"Y coords as text: {text_y[:200]}")

# Method 3: Convert to integers and look for patterns
# The "152" from DNA challenge might be relevant here too
print(f"\nFirst 20 coordinates:")
for i, (x, y) in enumerate(all_coords[:20]):
    print(f"{i}: X={x:.4f}, Y={y:.4f}")

# Check if coordinates spell out flag when converted
if '0x1337' in text_x:
    print(f"\n🚩 FLAG in X: {text_x}")
elif '0x1337' in text_y:
    print(f"\n🚩 FLAG in Y: {text_y}")
