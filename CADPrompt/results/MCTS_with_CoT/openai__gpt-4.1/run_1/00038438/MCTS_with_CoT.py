import cadquery as cq
import math

# Diagonals
D1 = 0.375     # length of longer diagonal
D2 = 0.11438   # length of shorter diagonal
H = 0.75       # extrusion height

# Rhombus vertices (centered at origin)
# Vertices at the ends of the diagonals
v1 = ( D1/2, 0)
v2 = ( 0,  D2/2)
v3 = (-D1/2, 0)
v4 = ( 0, -D2/2)

# Create rhombus sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline([v1, v2, v3, v4, v1])
    .close()
    .extrude(H)
)

result.val().exportStl("MCTS_with_CoT.stl")