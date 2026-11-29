import cadquery as cq
import math

side_length = 1.00328
num_sides = 8
extrude_height = 0.271665
rotate_z_deg = 22.4
rotate_x_deg = -90
translate_vec = (-0.176576, 0, 0.286546)

circumradius = side_length / (2 * math.sin(math.pi / num_sides))

octagon = (
    cq.Workplane("XY")
    .polygon(num_sides, 2 * circumradius)
    .extrude(extrude_height)
)

actual_height = octagon.val().BoundingBox().zlen
if not math.isclose(actual_height, extrude_height, abs_tol=1e-6):
    raise ValueError(f"Extrusion height mismatch: {actual_height} vs {extrude_height}")

result = octagon.rotate((0, 0, 0), (0, 0, 1), rotate_z_deg)
result = result.rotate((0, 0, 0), (1, 0, 0), rotate_x_deg)
result = result.translate(translate_vec)

result.val().exportStl("MCTS_with_Const.stl")
