import cadquery as cq
import math
# Create main cylinder
result = cq.Workplane("XY").circle(1.5/2).extrude(0.375)
# Cut central hole all the way through
result = result.faces(">Z").workplane().center(0,0).hole(0.1875, 0.375)
# Define triangle vertices for the 3 holes (equilateral, 120 deg apart)
hole_radius = 0.24375
num_holes = 3
angles = [i*120 for i in range(num_holes)]
positions = [(hole_radius*math.cos(math.radians(a)), hole_radius*math.sin(math.radians(a))) for a in angles]
# Cut the 3 small holes all the way through
result = result.faces(">Z").workplane().pushPoints(positions).hole(0.1125, 0.375)
result.val().exportStl("MCTS_with_Const.stl")
