import cadquery as cq

rect_width = 0.75
rect_height = 0.5
extrude_depth = 0.25
cutout_size = 0.25

cutout_center_x = 0
cutout_top_y = rect_height / 2
cutout_bottom_y = cutout_top_y - cutout_size
cutout_center_y = (cutout_top_y + cutout_bottom_y) / 2

wp = cq.Workplane("XY")
profile = (
    wp
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
    .faces(">Z")
    .workplane()
    .center(0, cutout_bottom_y + cutout_size / 2)
    .rect(cutout_size, cutout_size)
    .cutBlind(-extrude_depth)
)

result = profile
result.val().exportStl("MCTS_with_Const.stl")