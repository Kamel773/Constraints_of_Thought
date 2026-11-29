import cadquery as cq

# Dimensions
length = 0.00875    # X
width = 0.74801     # Y
height = 0.03125    # Z

# Cutout dimensions
cutout_width = 0.1625   # along Y (width)
cutout_height = 0.0125  # along Z (height)
cutout_offset_left = 0.01875  # along Y from left edge

# Create the base rectangle (centered at origin by default)
base = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Determine cutout rectangle center position
# The cutout sits on the bottom face (Z=0), left edge offset along Y, bottom edge flush with Z=0
# Since CadQuery centers rectangles on (0,0), we need to compute the center position for the cutout:
# Y center = (-width/2) + cutout_offset_left + (cutout_width/2)
# X center = 0 (since cutout runs full length)
# Z: The cutout is extruded downward from the bottom face

cutout_center_y = (-width/2) + cutout_offset_left + (cutout_width/2)

result = (
    base.faces('>Z').workplane(offset=-height)  # move to bottom face
    .transformed(offset=(0, cutout_center_y, 0))
    .rect(length, cutout_width)
    .cutBlind(-cutout_height)  # cut downward
)

# Export to STL
result.val().exportStl("MCTS.stl")