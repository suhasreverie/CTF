
import shapefile
sf = shapefile.Reader("/home/suhas/CTF/You_And_Whose_File100_challenge/you_and_whose_file.shp")

# Check if the shapefile has z or m values
print(f"Shape type: {sf.shapeTypeName}")

# Try to access z and m values
for shape in sf.iterShapes():
    if hasattr(shape, 'z'):
        print(f"z values: {shape.z}")
    if hasattr(shape, 'm'):
        print(f"m values: {shape.m}")
