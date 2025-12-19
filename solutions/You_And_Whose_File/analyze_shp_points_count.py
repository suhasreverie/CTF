
import shapefile
sf = shapefile.Reader("/home/suhas/CTF/You_And_Whose_File100_challenge/you_and_whose_file.shp")
for shape in sf.iterShapes():
    print(len(shape.points))
