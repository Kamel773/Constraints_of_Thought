import cadquery as cq
import math
# The checker says the central hole is not through; fix by using the correct face and ensuring through_all
# Original code used result.faces("<Z").workplane().hole(center_hole_dia), which by default only goes through the object if the face is on the bottom. But to be sure, use .hole(..., depth=height+1) so it's definitely through.
diameter = 1.5
height = 0.375
center_hole_dia = 0.1875
small_hole_dia = 0.1125
offset = 0.24375
# Create base cylinder
result = cq.Workplane("XY").circle(diameter/2).extrude(height)
# Central through-hole (ensure through all)
result = result.faces("<Z").workplane().hole(center_hole_dia, depth=height+1)
# Triangular pattern for three holes
theta = [0, 120, 240]
points = [ (offset * math.cos(math.radians(a)), offset * math.sin(math.radians(a))) for a in theta ]
result = result.faces("<Z").workplane().pushPoints(points).hole(small_hole_dia, depth=height+1)
result.val().exportStl("MCTS_with_Const.stl")
