import cadquery as cq
import math
# Diagonal lengths
D1 = 0.375      # major diagonal
D2 = 0.11438   # minor diagonal
# Compute the four vertices of the rhombus (centered at origin)
verts = [
    ( D1/2,     0),
    (    0,  D2/2),
    (-D1/2,     0),
    (    0, -D2/2)
]
# Sketch the rhombus on the XY plane
rhombus = cq.Workplane("XY").polyline(verts).close()
# Extrude to the specified height
result = rhombus.extrude(0.75)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")