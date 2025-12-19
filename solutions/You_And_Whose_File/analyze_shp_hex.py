import shapefile
sf = shapefile.Reader("/home/suhas/CTF/You_And_Whose_File100_challenge/you_and_whose_file.shp")
for shape in sf.iterShapes():
    for p in shape.points:
        try:
            x = int(p[0] * 1000)
            y = int(p[1] * 1000)
            print(f"x: {x}, y: {y}")
        except:
            pass