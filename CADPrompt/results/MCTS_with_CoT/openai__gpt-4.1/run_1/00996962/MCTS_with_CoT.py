import cadquery as cq
# Plate dimensions
plate_length = 1.5
plate_width = 1.37143
plate_height = 0.078171
# Slot dimensions
slot_length = 0.085714
slot_height = plate_height
slot_width = slot_length
# Slot position: left edge is 0.685714 units from plate's left edge
slot_left_offset = 0.685714
# Calculate slot center X position
slot_center_x = slot_left_offset + slot_length/2 - plate_length/2
# The front face is at Z = plate_height/2
result = (
    cq.Workplane("XY")
    .rect(plate_length, plate_width)
    .extrude(plate_height)
    .faces(">X")
    .workplane(centerOption="CenterOfBoundBox")
    .center(slot_center_x, 0)
    .rect(slot_length, slot_height)
    .cutBlind(-plate_width)
)
result.val().exportStl("MCTS_with_CoT.stl")