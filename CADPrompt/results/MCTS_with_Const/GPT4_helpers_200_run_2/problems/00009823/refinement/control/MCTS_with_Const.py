import cadquery as cq
import math
num_sides = 6
side_length = 1.5
height = 0.016238
radius = side_length / (2 * math.sin(math.pi / num_sides))
result = cq.Workplane('XY').polygon(num_sides, radius).extrude(height)
result.val().exportStl('MCTS_with_Const.stl')