import cadquery as cq
# Plate dimensions
plate_length = 1.5
plate_width = 1.37143
plate_height = 0.078171
# Groove dimensions
slot_length = 0.085714
slot_height = plate_height
slot_left_offset = 0.685714
# Create the base plate
plate = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_height)
# Calculate groove center position relative to plate
slot_center_x = -plate_length / 2 + slot_left_offset + slot_length / 2
slot_center_y = 0
slot_center_z = plate_height / 2
# Create the slot on the front face and cut through the plate
result = plate.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(slot_center_x, 0, 0)).rect(slot_length, slot_height).cutBlind(-plate_width)
result.val().exportStl("MCTS_with_CoT.stl")