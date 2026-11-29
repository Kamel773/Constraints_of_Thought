import cadquery as cq

base_length = 0.9375
base_width = 1.5
base_height = 0.375

l_arm1_length = 0.234375
l_arm1_height = 0.328125
l_arm2_length = base_length
l_thickness = 0.234375
l_extrude = 0.234375

base = cq.Workplane("XY").box(base_length, base_width, base_height)

l_points = [
    (0, 0),
    (0, l_arm1_height),
    (l_arm1_length, l_arm1_height),
    (l_arm1_length, l_thickness),
    (l_arm2_length, l_thickness),
    (l_arm2_length, 0),
    (0, 0)
]

base_min_x = -base_length / 2
base_max_y = base_width / 2

l_shape = (
    cq.Workplane("XY")
    .workplane(offset=base_height / 2)
    .transformed(offset=(base_min_x, base_max_y, 0))
    .polyline(l_points)
    .close()
    .extrude(l_extrude)
)

result = base.union(l_shape)
result = result.translate((0, 0, -base_height / 2))
result.val().exportStl("MCTS_with_Const.stl")
