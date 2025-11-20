
import shapefile
sf = shapefile.Reader("/home/suhas/CTF/You_And_Whose_File100_challenge/you_and_whose_file.shp")

# Get all x-coordinates
x_coords = []
for shape in sf.iterShapes():
    for p in shape.points:
        x_coords.append(p[0])

print(f"Found {len(x_coords)} x-coordinates")

# Normalize and scale
min_x = min(x_coords)
max_x = max(x_coords)

print(f"x range: ({min_x}, {max_x})")

flag = ""
for x in x_coords:
    # scale to 0-255
    scaled_x = int(((x - min_x) / (max_x - min_x)) * 255)
    try:
        flag += chr(scaled_x)
    except:
        print(f"Error converting {scaled_x} to char")

print(flag)
