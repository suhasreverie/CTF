
import shapefile
sf = shapefile.Reader("/home/suhas/CTF/You_And_Whose_File100_challenge/you_and_whose_file.shp")

# Get all x-coordinates
x_coords = []
for shape in sf.iterShapes():
    for p in shape.points:
        x_coords.append(p[0])

# Normalize and scale
min_x = min(x_coords)
max_x = max(x_coords)

flag = ""
for x in x_coords:
    # scale to 0-255
    scaled_x = int(((x - min_x) / (max_x - min_x)) * 255)
    flag += chr(scaled_x)

print(flag)
