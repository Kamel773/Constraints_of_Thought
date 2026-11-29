import cadquery as cq
# Create cylinder with diameter 0.6, height 1.5
cyl_diam = 0.6
cyl_height = 1.5
cylinder = cq.Workplane("XY").circle(cyl_diam / 2).extrude(cyl_height)
# Cut rectangular slot from top center
slot_length = 0.235  # along X
slot_width = cyl_diam  # along Y
slot_depth = 0.292  # along Z
slot = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(slot_length, slot_width)
    .extrude(-slot_depth)
)
# Position slot at top center (starts at Z = cyl_height)
slot = slot.translate((0, 0, cyl_height))
result = cylinder.cut(slot)
result.val().exportStl("MCTS_with_Const.stl")