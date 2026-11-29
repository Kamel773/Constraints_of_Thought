import cadquery as cq
import math
# Rhombus diagonals
length = 0.375
width = 0.11438
# Half-diagonals
lx = length / 2
wy = width / 2
# Vertices of rhombus centered at origin
pts = [(0, wy), (lx, 0), (0, -wy), (-lx, 0)]
# Create 2D rhombus
wp = cq.Workplane("XY").polyline(pts).close()
# Extrude to height 0.75
result = wp.extrude(0.75)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")