import cadquery as cq

base_length = 0.9375
base_width = 1.5
base_height = 0.375

l_arm_short_length = 0.234375
l_arm_short_height = 0.328125
l_arm_long_length = base_length
l_thickness = l_arm_short_length
l_height = l_arm_short_height

base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

l_x0 = -base_length/2
l_y0 = base_width/2
l_points = [
    (l_x0, l_y0),
    (l_x0 + l_thickness, l_y0),
    (l_x0 + l_thickness, l_y0 - l_height),
    (l_x0 + l_arm_long_length, l_y0 - l_height),
    (l_x0 + l_arm_long_length, l_y0 - l_height - l_thickness),
    (l_x0, l_y0 - l_height - l_thickness),
    (l_x0, l_y0)
]

l_shape = (
    cq.Workplane("XY")
    .moveTo(l_points[0][0], l_points[0][1])
    .polyline(l_points[1:])
    .close()
    .workplane(offset=base_height)
    .extrude(l_thickness)
)

result = base.union(l_shape)
result = result.translate((0, 0, base_height/2))
result.val().exportStl("MCTS_with_CoT.stl")