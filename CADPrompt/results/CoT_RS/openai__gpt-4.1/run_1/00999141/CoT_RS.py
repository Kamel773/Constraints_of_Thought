import cadquery as cq
import math

# Parameters
y0 = 0.0  # bottom edge y-coordinate
y1 = 0.722001  # top edge y-coordinate
bottom_length = 0.628103
center_shift = 0.009237  # top edge shift to right
extrude_height = 0.011084
final_translate = -0.018474  # shift left after extrusion
top_length = 0.240157

# Calculate centers
bottom_center_x = 0.0

top_center_x = bottom_center_x + center_shift

# X coordinates for bottom and top edge endpoints
bl_x = bottom_center_x - bottom_length / 2  # bottom left
br_x = bottom_center_x + bottom_length / 2  # bottom right
tl_x = top_center_x - top_length / 2        # top left
tr_x = top_center_x + top_length / 2        # top right

# Vertices (in order)
vertices = [
    (bl_x, y0),  # bottom left
    (br_x, y0),  # bottom right
    (tr_x, y1),  # top right
    (tl_x, y1)   # top left
]

# Create the 2D trapezium sketch
result = (
    cq.Workplane("XY")
    .polyline(vertices)
    .close()
    .extrude(extrude_height)
    .translate((final_translate, 0, 0))
)

# Export as STL
result.val().exportStl("CoT_RS.stl")