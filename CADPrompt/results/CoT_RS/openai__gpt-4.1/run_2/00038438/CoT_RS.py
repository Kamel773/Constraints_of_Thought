import cadquery as cq
import math

# Parameters
d1 = 0.375     # Length of the rhombus (long diagonal)
d2 = 0.11438   # Width of the rhombus (short diagonal)
height = 0.75  # Extrusion height

# Calculate the four vertices of the rhombus centered at (0,0)
v1 = (d1/2, 0)
v2 = (0, d2/2)
v3 = (-d1/2, 0)
v4 = (0, -d2/2)

# Create the 2D rhombus profile
rhombus = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v4, v1])
    .close()
)

# Extrude the rhombus profile
result = rhombus.extrude(height)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
