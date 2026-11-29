import cadquery as cq

length = 1.05964
width = 0.56859
height = 0.26362

cut_length = length / 4  # 0.26491
cut_width = width
cut_height = height * 0.75  # 0.197715

# Calculate cutout center position
cutout_center_x = (length / 2) - (cut_length / 2)
cutout_center_y = 0
cutout_center_z = (height / 2) - (cut_height / 2)

result = cq.Workplane("XY").box(length, width, height)
result = result.cut(
    cq.Workplane("XY")
    .transformed(offset=(cutout_center_x, cutout_center_y, cutout_center_z))
    .box(cut_length, cut_width, cut_height)
)

result.val().exportStl("MCTS_with_Const.stl")
