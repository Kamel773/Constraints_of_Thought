import cadquery as cq
# Dimensions
length = 1.5
width = 1.37143
height = 0.078171
slot_length = 0.085714
slot_height = height
slot_offset_from_left = 0.685714
# Create the base plate
result = cq.Workplane("XY").box(length, width, height)
# Calculate slot center position in X (from left edge)
slot_center_x = -length/2 + slot_offset_from_left + slot_length/2
# Cut the slot: slot is on the front face (YZ plane at -Z), through the plate in Y
result = (
    result.faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(slot_center_x, 0)
    .rect(slot_length, slot_height)
    .cutThruAll()
)
result.val().exportStl("MCTS_with_Const.stl")
