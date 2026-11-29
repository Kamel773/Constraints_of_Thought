import cadquery as cq
import math
side_length = 1.5
num_sides = 6
prism_height = 0.016238
radius = side_length / (2 * math.sin(math.pi / num_sides))
# For a regular polygon, the 'polygon' method's size argument is the circumscribed circle's diameter.
# So we need to provide diameter, not radius.
diameter = 2 * radius
hex_base = cq.Workplane("XY").polygon(num_sides, diameter)
result = hex_base.extrude(prism_height)
result.val().exportStl("MCTS_with_Const.stl")