import cadquery as cq
import math

# Parameters
d1 = 0.375      # Length of rhombus (along major axis)
d2 = 0.11438    # Width of rhombus (along minor axis)
height = 0.75   # Extrusion height

# Calculate half-diagonals
hx = d1 / 2
hy = d2 / 2

# The four vertices of the rhombus, centered at (0, 0)
pts = [
    (hx, 0),
    (0, hy),
    (-hx, 0),
    (0, -hy)
]

# Create the rhombus, extrude it
result = (
    cq.Workplane("XY")
      .polyline(pts)
      .close()
      .extrude(height)
)

# Export
result.val().exportStl("CoT_RS.stl")