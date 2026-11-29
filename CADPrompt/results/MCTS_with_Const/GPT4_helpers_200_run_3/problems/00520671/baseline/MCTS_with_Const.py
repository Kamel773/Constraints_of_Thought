import cadquery as cq
base = cq.Workplane("XY").circle(1.5/2).extrude(0.06)
second = cq.Workplane("XY").circle(0.75/2).extrude(0.375)
model = base.union(second)
base_radius = 1.5/2
second_radius = 0.75/2
padding = 0.12
rect_length = 0.21
rect_width = 0.45
rect_center_x = (base_radius - padding) - (rect_length/2)
rect_center_y = 0
rect_height = 0.45
rect_z_offset = -0.01
cutout = (cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(rect_height).translate((0, 0, rect_z_offset))
)
result = model.cut(cutout)
result.val().exportStl("MCTS_with_Const.stl")