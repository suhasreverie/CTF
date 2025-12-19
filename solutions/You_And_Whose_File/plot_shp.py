#!/usr/bin/env python3
import shapefile
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend
import matplotlib.pyplot as plt

sf = shapefile.Reader("you_and_whose_file.shp")

# Plot all shapes
fig, ax = plt.subplots(figsize=(16, 4))

for shape in sf.shapes():
    x = [i[0] for i in shape.points]
    y = [i[1] for i in shape.points]
    ax.plot(x, y, 'b-', linewidth=2)
    ax.fill(x, y, alpha=0.3)

ax.set_aspect('equal')
ax.invert_yaxis()  # Flip Y axis to read normally
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('shapefile_flag.png', dpi=150, bbox_inches='tight')
print("Saved visualization to shapefile_flag.png")
print("The shapes form text when plotted!")

# Try to auto-detect text
print("\nShapes likely spell out the flag visually")
print("Open shapefile_flag.png to read it!")
