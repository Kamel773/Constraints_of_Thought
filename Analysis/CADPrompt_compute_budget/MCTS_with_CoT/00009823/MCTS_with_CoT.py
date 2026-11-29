import cadquery as cq
import math
side_length = 1.5
num_sides = 6
radius = side_length / (2 * math.sin(math.pi / num_sides))
result = cq.Workplane('XY').polygon(num_sides, radius).extrude(0.016238)
result.val().exportStl('MCTS_with_CoT.stl')