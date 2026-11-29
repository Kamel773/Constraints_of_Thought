import cadquery as cq
import math

# Trapezium parameters
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
extrude_depth = 0.011084
center_shift = 0.009237  # shift of top edge to the right
final_translate = -0.018474  # shift entire plate to the left

# Calculate coordinates of the four vertices (counter-clockwise, starting from bottom-left)
# Bottom edge is at y=0, centered at x=0
x0 = -bottom_length / 2
x1 = bottom_length / 2
y0 = 0

# Top edge is at y=height, centered and shifted right by center_shift
x2 = -top_length / 2 + center_shift
x3 = top_length / 2 + center_shift
y1 = height

# List of vertices
points = [
    (x0, y0),   # Bottom left
    (x1, y0),   # Bottom right
    (x3, y1),   # Top right
    (x2, y1)    # Top left
]

# Create the 2D sketch
sketch = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude to 3D
plate = sketch.extrude(extrude_depth)

# Translate the plate to the left for final centering
plate = plate.translate((final_translate, 0, 0))

# Export to STL
plate.val().exportStl("CoT_RS.stl")
