import cadquery as cq
import math

# Parameters
bottom_length = 0.628103
height = 0.722001
top_length = 0.240157
extrude_height = 0.011084
top_shift = 0.009237  # Right shift of top edge
final_left_shift = 0.018474  # Final left shift of the plate

# Calculate positions of trapezium corners
# Bottom edge is centered at (0, 0)
bottom_left = (-bottom_length/2, 0)
bottom_right = (bottom_length/2, 0)

# Top edge is centered at (top_shift, height)
top_left = (top_shift - top_length/2, height)
top_right = (top_shift + top_length/2, height)

# Create the sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline([bottom_left, bottom_right, top_right, top_left])
    .close()
    .extrude(extrude_height)
    .translate((-final_left_shift, 0, 0))
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
