import cadquery as cq
import math

# Parameters
bottom_length = 0.628103
top_length = 0.240157
height = 0.722001
extrude_depth = 0.011084
top_offset = 0.009237  # Positive: shift right
overall_translate = -0.018474  # Shift left

# Calculate y positions
bottom_y = 0.0
top_y = height

# Bottom edge (centered at x=0)
bottom_left = (-bottom_length/2, bottom_y)
bottom_right = (bottom_length/2, bottom_y)

# Top edge (centered at top_offset)
top_left = (top_offset - top_length/2, top_y)
top_right = (top_offset + top_length/2, top_y)

# Sequence: bottom_left -> bottom_right -> top_right -> top_left -> close
points = [
    bottom_left,
    bottom_right,
    top_right,
    top_left
]

# Build the plate
result = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(extrude_depth)
      .translate((overall_translate, 0, 0))
)

# Export to STL
result.val().exportStl("CoT.stl")
