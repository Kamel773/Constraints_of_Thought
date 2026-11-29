import cadquery as cq
import math
# Create base cylinder
diameter = 1.5
height = 0.375
result = cq.Workplane("XY").circle(diameter/2).extrude(height)
# Central through-hole
center_hole_dia = 0.1875
result = result.faces("<Z").workplane().hole(center_hole_dia)
# Triangular pattern for three holes
offset = 0.24375
small_hole_dia = 0.1125
angles = [0, 120, 240]
points = [ (offset * math.cos(math.radians(a)), offset * math.sin(math.radians(a))) for a in angles ]
result = result.faces("<Z").workplane().pushPoints(points).hole(small_hole_dia)
# Export STL
result.val().exportStl("MCTS_with_Const.stl")