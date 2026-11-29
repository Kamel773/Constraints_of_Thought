import cadquery as cq
import math
side_length = 1.5
num_sides = 6
radius = side_length / (2 * math.sin(math.pi / num_sides))
height = 0.016238
result = cq.Workplane('XY').polygon(num_sides, 2 * radius * math.sin(math.pi / num_sides)).extrude(height)
result.val().exportStl("MCTS_with_CoT.stl")