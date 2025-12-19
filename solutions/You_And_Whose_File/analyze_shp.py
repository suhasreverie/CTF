
import shapefile
sf = shapefile.Reader("you_and_whose_file.shp")
shapes = sf.shapes()
for shape in shapes:
    print(shape.points)
