import cadquery as cq
# Plate dimensions
plate_length = 1.5
plate_width = 1.37143
plate_height = 0.078171
# Groove dimensions
slot_length = 0.085714
slot_height = plate_height
slot_start_from_left = 0.685714
# Create base plate
result = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_height)
# Calculate slot center position relative to the plate center
slot_left_edge_x = -plate_length/2 + slot_start_from_left
slot_center_x = slot_left_edge_x + slot_length/2
# Cut the slot through the plate
result = result.faces('>X').workplane(centerOption='CenterOfMass')\
    .center(slot_center_x, 0)\
    .rect(slot_length, slot_height)\
    .cutBlind(-plate_width)
result.val().exportStl("MCTS_with_CoT.stl")