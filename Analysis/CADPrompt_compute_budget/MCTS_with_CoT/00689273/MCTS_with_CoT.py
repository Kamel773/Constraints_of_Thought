import cadquery as cq

# Parameters
cyl_dia = 0.651607
cyl_height = 0.325804
mp_length = 0.839006
mp_width = 0.201998
mp_height = 0.065161
slot_length = 0.18 * mp_length
slot_width = 0.65 * mp_width
slot_height = mp_height + 0.01

# Step 1: Cylinder base
whistle = cq.Workplane("XY").circle(cyl_dia / 2).extrude(cyl_height)

# Step 2: Rectangular mouthpiece
mp_offset = (mp_length - cyl_dia) / 2  # Amount to protrude out from cylinder surface
mp_z = cyl_height / 2 + mp_height / 2 + 0.01  # Raise mouthpiece slightly above cylinder top
mp = (
    cq.Workplane("XY")
    .box(mp_length, mp_width, mp_height)
    .translate((mp_offset, 0, mp_z))
)
whistle = whistle.union(mp)

# Step 3: Slot through the mouthpiece
slot_x = mp_offset + mp_length / 2 - slot_length / 2 - 0.02  # Slight margin from outer tip
slot = (
    cq.Workplane("XY")
    .box(slot_length, slot_width, slot_height)
    .translate((slot_x, 0, mp_z))
)
whistle = whistle.cut(slot)

whistle.val().exportStl("MCTS_with_CoT.stl")