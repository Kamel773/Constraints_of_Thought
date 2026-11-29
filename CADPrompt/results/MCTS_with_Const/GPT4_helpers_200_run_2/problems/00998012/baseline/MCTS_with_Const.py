import cadquery as cq
base_length = 0.9375
base_width = 1.5
base_height = 0.375
l_arm_short = 0.234375
l_height = 0.328125
l_arm_long = base_length
base = cq.Workplane("XY").box(base_length, base_width, base_height)
l_profile = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm_short, 0)
    .lineTo(l_arm_short, l_height)
    .lineTo(l_arm_long, l_height)
    .lineTo(l_arm_long, l_height - l_arm_short)
    .lineTo(l_arm_short, l_height - l_arm_short)
    .close()
    .consolidateWires()
)
l_profile_wire = l_profile.wire()
l_profile_solid = l_profile.extrude(base_width)
l_profile_solid = l_profile_solid.translate((-(base_length/2)+(l_arm_long/2), 0, base_height/2 + l_height/2))
result = base.union(l_profile_solid)
result = result.translate((0, 0, base_height/2))
result.val().exportStl("MCTS_with_Const.stl")