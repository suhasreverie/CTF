
import shapefile
sf = shapefile.Reader("/home/suhas/CTF/You_And_Whose_File100_challenge/you_and_whose_file.shp")
flag = ""
for shape in sf.iterShapes():
    for p in shape.points:
        try:
            # Round the coordinates and convert to int
            x = int(round(p[0] * 100))
            y = int(round(p[1] * 100))
            # Hope that the characters are in the ASCII range
            flag += chr(x)
            flag += chr(y)
        except:
            pass
print(flag)
