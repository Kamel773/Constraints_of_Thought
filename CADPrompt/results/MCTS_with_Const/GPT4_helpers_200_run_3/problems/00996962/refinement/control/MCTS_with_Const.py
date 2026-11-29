import cadquery as cq
# Dimensions
length = 1.5
width = 1.37143
height = 0.078171
slot_length = 0.085714
slot_height = height
slot_left_offset = 0.685714
# Build plate (bottom at Z=0)
plate = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
# Calculate slot center X (from left edge)
slot_center_x = -length/2 + slot_left_offset + slot_length/2
slot_center_y = 0
slot_center_z = height/2  # Centered on plate's height
# Cut slot: on front face (Z=height), rectangle in XY plane
result = (
    plate.faces(">Z")
    .workplane(origin=(0,0,height))
    .center(slot_center_x, slot_center_y)
    .rect(slot_length, slot_height, centered=(True, True))
    .cutBlind(-width)
)
result.val().exportStl("MCTS_with_Const.stl")
