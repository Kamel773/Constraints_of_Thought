import cadquery as cq

# Dimensions
base_length = 0.00875
base_width = 0.74801
base_height = 0.03125
cutout_width = 0.1625
cutout_height = 0.0125
cutout_offset_left = 0.01875

# Base rectangle is centered at origin
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

# Calculate cutout position: lower left corner is cutout_offset_left from left edge, on bottom face
base_left_x = -base_length / 2
cutout_center_x = base_left_x + cutout_offset_left + cutout_width / 2
cutout_center_y = 0  # Centered along Y axis unless specified otherwise
cutout_center_z = -base_height / 2 + cutout_height / 2  # On bottom face

# Cutout is extruded upwards through the base
result = result.faces('>Z').workplane(origin=(cutout_center_x, cutout_center_y)).rect(cutout_width, cutout_height).cutBlind(-base_height)

result.val().exportStl("MCTS_with_CoT.stl")