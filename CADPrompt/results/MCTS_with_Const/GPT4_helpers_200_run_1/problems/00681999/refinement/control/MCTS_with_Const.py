import cadquery as cq

rect_width = 0.75
rect_height = 0.5
extrude_depth = 0.25
cutout_size = 0.25

# Rectangle is centered at (0,0), so top edge is at y = +rect_height/2
# The square cutout's top edge aligns with the rectangle's top edge (y = +rect_height/2)
# The cutout extends downward by cutout_size, so its bottom edge is at y = rect_height/2 - cutout_size
# Its center y is halfway between these: (rect_height/2 + (rect_height/2 - cutout_size)) / 2 = rect_height/2 - cutout_size/2
cutout_center_x = 0
cutout_center_y = rect_height/2 - cutout_size/2

profile = (
    cq.Workplane("XY")
    .rect(rect_width, rect_height)
    .extrude(extrude_depth)
    .faces(">Z")
    .workplane()
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_size, cutout_size)
    .cutBlind(-extrude_depth)
)

result = profile
result.val().exportStl("MCTS_with_Const.stl")
