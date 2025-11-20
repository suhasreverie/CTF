
import shapefile
sf = shapefile.Reader("/home/suhas/CTF/You_And_Whose_File100_challenge/you_and_whose_file.shp")
min_x, min_y = float('inf'), float('inf')
max_x, max_y = float('-inf'), float('-inf')
for shape in sf.iterShapes():
    for p in shape.points:
        min_x = min(min_x, p[0])
        min_y = min(min_y, p[1])
        max_x = max(max_x, p[0])
        max_y = max(max_y, p[1])
print(f"x range: ({min_x}, {max_x})")
print(f"y range: ({min_y}, {max_y})")
