import cadquery as cq

# Dimensions
length = 0.00875  # X direction
width = 0.74801   # Y direction
height = 0.03125  # Z direction

# Cutout dimensions and position
cutout_width = 0.1625    # along Y
cutout_height = 0.0125   # along Z
cutout_offset_y = 0.01875  # from left edge (along Y)

# Create base solid (centered at origin)
result = cq.Workplane('XY').box(length, width, height)

# Calculate cutout center position
# Since the box is centered at (0,0,0), the lower left corner is:
# X: -length/2, Y: -width/2, Z: -height/2
cutout_center_x = 0  # cutout spans entire length (along X), so center at 0
cutout_center_y = -width/2 + cutout_offset_y + cutout_width/2
cutout_center_z = -height/2 + cutout_height/2

# Cut the rectangular pocket through the base
result = result.faces('>Z').workplane(origin=(cutout_center_x, cutout_center_y)) \
    .rect(length, cutout_width, centered=(True, True)) \
    .cutBlind(-cutout_height)

# Export the resulting solid
result.val().exportStl("MCTS_with_Const.stl")
