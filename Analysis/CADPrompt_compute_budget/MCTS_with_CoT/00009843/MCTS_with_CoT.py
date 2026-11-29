import cadquery as cq
import math
base_length = 1.40217
base_width = 0.062517
base_height = 0.75
second_length = 1.27174
second_width = 0.103421
second_height = 0.75
trapezoid_base_width = 1.33696
trapezoid_top_width = 1.23696
trapezoid_height = 0.75
trapezoid_thickness = 0.103421
result = cq.Workplane("XY").box(base_length, base_width, base_height)
second_z_pos = (base_height + second_height) / 2
result = result.union(
    cq.Workplane("XY").box(second_length, second_width, second_height).translate((0, 0, second_z_pos))
)
trapezoid_offset_z = base_height + second_height + trapezoid_height / 2
half_base = trapezoid_base_width / 2
half_top = trapezoid_top_width / 2
trapezoid_profile = [
    (-half_base, 0),
    (half_base, 0),
    (half_top, trapezoid_height),
    (-half_top, trapezoid_height)
]
trapezoid = (
    cq.Workplane("XY")
    .polyline(trapezoid_profile)
    .close()
    .extrude(trapezoid_thickness)
    .translate((0, 0, trapezoid_offset_z))
)
result = result.union(trapezoid)
result.val().exportStl("MCTS_with_CoT.stl")