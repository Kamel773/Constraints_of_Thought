import cadquery as cq
import math

num_sides = 8
side_length = 1.00328
extrude_height = 0.271665
rot_z_deg = 22.4
rot_x_deg = -90
translate_vec = (-0.176576, 0, 0.286546)

angle = math.pi / num_sides
radius = side_length / (2 * math.sin(math.pi / num_sides))

result = cq.Workplane("XY").polygon(num_sides, 2 * radius).extrude(extrude_height)
result = result.rotate((0, 0, 0), (0, 0, 1), rot_z_deg)
result = result.rotate((0, 0, 0), (1, 0, 0), rot_x_deg)
result = result.translate(translate_vec)

result.val().exportStl("MCTS_with_Const.stl")
