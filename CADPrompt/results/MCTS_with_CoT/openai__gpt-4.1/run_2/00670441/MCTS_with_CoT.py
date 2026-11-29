import cadquery as cq
import math
side = 1.00328
n_sides = 8
radius = side / (2 * math.sin(math.pi / n_sides))
octagon = cq.Workplane('XY').polygon(n_sides, 2 * radius)
solid = octagon.extrude(0.271665)
rotated = solid.rotate((0, 0, 0), (0, 0, 1), 22.4)
rotated = rotated.rotate((0, 0, 0), (1, 0, 0), -90)
translated = rotated.translate((-0.176576, 0, 0.286546))
translated.val().exportStl("MCTS_with_CoT.stl")