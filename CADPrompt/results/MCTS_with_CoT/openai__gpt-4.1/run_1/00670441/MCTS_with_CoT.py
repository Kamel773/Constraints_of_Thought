import cadquery as cq
import math
side_length = 1.00328
num_sides = 8
radius = side_length / (2 * math.sin(math.pi / num_sides))
octagon = cq.Workplane("XY").polygon(num_sides, radius)
solid = octagon.extrude(0.271665)
solid = solid.rotate((0, 0, 0), (0, 0, 1), 22.4)
solid = solid.rotate((0, 0, 0), (1, 0, 0), -90)
solid = solid.translate((-0.176576, 0, 0.286546))
solid.val().exportStl("MCTS_with_CoT.stl")