import cadquery as cq
# Plate dimensions
length = 1.5
width = 1.37143
height = 0.078171
# Slot dimensions and position
groove_width = 0.085714
groove_height = height
groove_left_edge = 0.685714
# Create the base plate
result = cq.Workplane('XY').box(length, width, height)
# Calculate slot center X (centered vertically, in the width direction)
slot_center_x = -length/2 + groove_left_edge + groove_width/2
slot_center_y = 0  # centered on Y
slot_center_z = height/2  # on the 'front' face (top of extrusion)
# Cut the slot through the plate (along Y axis)
result = result.faces('>Z').workplane(centerOption='CenterOfMass') \
    .center(slot_center_x, 0) \
    .rect(groove_width, groove_height) \
    .cutBlind(-width)
# Export the result as STL
result.val().exportStl("MCTS_with_Const.stl")