import cadquery as cq
import math

# Parameters
diagonal_major = 0.375  # Length (major diagonal)
diagonal_minor = 0.11438  # Width (minor diagonal)
height = 0.75  # Extrusion height

# Calculate vertices of the rhombus centered at the origin
# The diagonals of a rhombus bisect each other at right angles
# The endpoints are at (±major/2, 0) and (0, ±minor/2)
pts = [
    ( diagonal_major/2, 0),
    (0,  diagonal_minor/2),
    (-diagonal_major/2, 0),
    (0, -diagonal_minor/2)
]

# Create the 2D rhombus
rhombus = cq.Workplane("XY").polyline(pts).close()

# Extrude to the specified height
result = rhombus.extrude(height)

# Export as STL
result.val().exportStl("CoT.stl")