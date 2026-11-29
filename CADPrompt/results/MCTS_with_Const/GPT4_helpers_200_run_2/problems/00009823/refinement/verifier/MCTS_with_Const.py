import cadquery as cq
import math
# Parameters
num_sides = 6
side_length = 1.5
height = 0.016238
# Calculate the circumradius of a regular hexagon given side length
# circumradius = side_length / (2 * sin(pi/num_sides))
circumradius = side_length / (2 * math.sin(math.pi / num_sides))
# Create the hexagonal prism
result = cq.Workplane('XY').polygon(num_sides, 2 * circumradius).extrude(height)
# Export to STL
result.val().exportStl('MCTS_with_Const.stl')
