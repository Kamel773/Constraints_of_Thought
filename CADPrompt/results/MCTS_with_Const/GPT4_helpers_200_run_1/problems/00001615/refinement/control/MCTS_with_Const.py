import cadquery as cq
cyl_diam = 0.6
cyl_height = 1.5
slot_length = 0.235
slot_width = cyl_diam
slot_depth = 0.292
cylinder = cq.Workplane("XY").circle(cyl_diam / 2).extrude(cyl_height)
slot = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(slot_length, slot_width)
    .extrude(slot_depth)
    .translate((0, 0, cyl_height - slot_depth/2))
)
result = cylinder.cut(slot)
result.val().exportStl("MCTS_with_Const.stl")