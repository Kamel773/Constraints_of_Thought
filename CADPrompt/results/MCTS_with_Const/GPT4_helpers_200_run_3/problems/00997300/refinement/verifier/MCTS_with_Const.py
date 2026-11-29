import cadquery as cq
import math
result = cq.Workplane("XY").circle(1.5/2).extrude(0.375)
result = result.faces("<Z").workplane().hole(0.1875)
hole_radius = 0.24375
num_holes = 3
angles = [i * 120 for i in range(num_holes)]
positions = [(hole_radius * math.cos(math.radians(a)), hole_radius * math.sin(math.radians(a))) for a in angles]
result = result.faces("<Z").workplane().pushPoints(positions).hole(0.1125)
result.val().exportStl("MCTS_with_Const.stl")