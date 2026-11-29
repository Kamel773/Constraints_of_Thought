import cadquery as cq
import math

# Parameters
d1 = 0.375      # Length of rhombus
w = 0.11438     # Width of rhombus
height = 0.75   # Extrusion height

# Calculate half-diagonals
d2 = w
half_d1 = d1 / 2
half_d2 = d2 / 2

# Vertices of rhombus centered at origin
points = [
    ( half_d1,      0),
    (     0,  half_d2),
    (-half_d1,      0),
    (     0, -half_d2)
]

# Build the 2D rhombus profile
profile = cq.Workplane("XY").polyline(points + [points[0]]).close()

# Extrude to 3D
result = profile.extrude(height)

# Export as STL
result.val().exportStl("CoT_RS.stl")