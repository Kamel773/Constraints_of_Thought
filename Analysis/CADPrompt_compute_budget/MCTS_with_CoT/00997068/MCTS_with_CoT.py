import cadquery as cq

# Dimensions
base_length = 0.00875
base_width = 0.74801
base_height = 0.03125
cutout_width = 0.1625
cutout_height = 0.0125
cutout_offset_x = 0.01875

# Create the base rectangle and extrude
result = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Calculate the cutout's center position on the bottom face
# The base is centered at (0,0), so left edge x = -base_length/2, bottom edge y = -base_width/2
# The lower left corner of the cutout is offset cutout_offset_x from the left edge
cutout_center_x = (-base_length / 2) + cutout_offset_x + (cutout_width / 2)
cutout_center_y = (-base_width / 2) + (cutout_height / 2)

# Make the cutout by subtracting a box from the base
result = result.faces("<Z").workplane().center(cutout_center_x, cutout_center_y).rect(cutout_width, cutout_height).cutBlind(-base_height)

result.val().exportStl("MCTS_with_CoT.stl")