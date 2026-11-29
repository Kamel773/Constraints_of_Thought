import cadquery as cq
import math
side_length = 1.5
num_sides = 6
extrude_height = 0.016238
radius = side_length / (2 * math.sin(math.pi / num_sides))
result = cq.Workplane('XY').polygon(num_sides, side_length).extrude(extrude_height)
result.val().exportStl('MCTS_with_Const.stl')