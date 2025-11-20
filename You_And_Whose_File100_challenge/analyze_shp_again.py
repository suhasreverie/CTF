
import shapefile
sf = shapefile.Reader("/home/suhas/CTF/You_And_Whose_File100_challenge/you_and_whose_file.shp")
for shape in sf.iterShapes():
    for p in shape.points:
        # Attempt to convert the coordinates to integers and then to characters
        try:
            # Multiply by a factor to get to the ASCII range
            char1 = chr(int(p[0] * 100))
            char2 = chr(int(p[1] * 100))
            print(f"{char1}{char2}", end='')
        except:
            pass
print()
