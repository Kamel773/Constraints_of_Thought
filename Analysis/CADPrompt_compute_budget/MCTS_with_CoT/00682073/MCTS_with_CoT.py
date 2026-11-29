import cadquery as cq
# Step 1: Create the base rectangle sketch
result = cq.Workplane('XY').rect(0.75, 0.5).extrude(0.75)
# Step 2: Prepare to cut the central rectangle (the 'U' slot)
# The slot is 0.25 (length, X direction) x 0.5 (height, Y direction), placed at the top, centered horizontally
slot_length = 0.25
slot_height = 0.5
block_length = 0.75
block_width = 0.5
block_height = 0.75
# The center of the slot along X is at 0 (centered)
# The slot along Y is aligned to the top edge: the slot's center Y is at + (block_width/2 - slot_height/2)
slot_center_y = (block_width/2) - (slot_height/2)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').center(0, slot_center_y).rect(slot_length, slot_height).cutBlind(-0.25)
result.val().exportStl("MCTS_with_CoT.stl")