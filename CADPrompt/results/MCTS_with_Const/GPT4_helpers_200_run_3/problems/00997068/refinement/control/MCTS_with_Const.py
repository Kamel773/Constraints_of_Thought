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

# The bottom face (minimum Z) is at Z = -height/2
# Cutout position: left edge is at Y = -width/2
# Cutout should be positioned 0.01875 units from left edge (Y), on bottom face

# Center of cutout (in Y):
cutout_center_y = -width/2 + cutout_offset_y + cutout_width/2
# Center of cutout (in Z): on the bottom face, so Z = -height/2 + cutout_height/2
cutout_center_z = -height/2 + cutout_height/2

# Make the cutout from the bottom face
result = result.faces('>Z[-2]').workplane(origin=(0, cutout_center_y)) \
    .rect(length, cutout_width, centered=(True, True)) \
    .cutBlind(-cutout_height)

result.val().exportStl("MCTS_with_Const.stl")
