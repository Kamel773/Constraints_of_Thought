import cadquery as cq
import math
# Dimensions
cyl_diam = 1.5
cyl_height = 0.375
center_hole_dia = 0.1875
small_hole_dia = 0.1125
offset = 0.24375
# Create base cylinder
result = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_height)
# Central through-hole
result = result.faces("<Z").workplane().hole(center_hole_dia)
# Three smaller holes in triangular pattern
angles = [0, 120, 240]
points = [(offset * math.cos(math.radians(a)), offset * math.sin(math.radians(a))) for a in angles]
result = result.faces("<Z").workplane().pushPoints(points).hole(small_hole_dia)
# Export STL
result.val().exportStl("MCTS_with_Const.stl")