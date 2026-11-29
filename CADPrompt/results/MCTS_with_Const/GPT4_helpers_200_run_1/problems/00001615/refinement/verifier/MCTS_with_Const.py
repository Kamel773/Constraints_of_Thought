import cadquery as cq
cyl_diam = 0.6
cyl_height = 1.5
slot_length = 0.235  # along X
slot_width = cyl_diam    # along Y
slot_depth = 0.292       # along Z (down)
cylinder = cq.Workplane("XY").circle(cyl_diam / 2).extrude(cyl_height)
# The slot must be centered in Y, but in X it must extend equally on both sides from the center (i.e., slot's center at (0,0)).
# The slot starts at the top (Z=cyl_height), so its bottom is at Z = cyl_height - slot_depth.
slot = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(slot_length, slot_width)
    .extrude(slot_depth)
    .translate((0, 0, cyl_height - slot_depth/2))
)
# Cut the slot from the cylinder
result = cylinder.cut(slot)
result.val().exportStl("MCTS_with_Const.stl")
