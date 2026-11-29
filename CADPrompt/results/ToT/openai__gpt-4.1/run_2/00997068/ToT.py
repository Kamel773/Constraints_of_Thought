import cadquery as cq

# Base rectangle dimensions
length = 0.00875      # X
width = 0.74801       # Y
height = 0.03125      # Z

# Cutout dimensions
cutout_width = 0.1625    # Y
cutout_height = 0.0125   # Z
cutout_offset_x = 0.01875 # X from the left edge

# Create base object
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# The base is centered at (0,0), so origin is at center
# To position the cutout:
# X (left edge): -length/2 + cutout_offset_x
# Y (bottom edge): -width/2

cutout_pos_x = -length/2 + cutout_offset_x + cutout_height/2  # Place cutout flush with bottom face
cutout_pos_y = -width/2 + cutout_width/2

# Cut the rectangular slot through from bottom face up
result = (
    result.faces('>Z')
    .workplane(origin=(0,0,height/2))  # Move to top face for cut, but we need to cut from bottom
    .transformed(offset=(cutout_pos_x, cutout_pos_y, -height/2 + cutout_height/2))
    .rect(cutout_height, cutout_width)
    .cutBlind(-cutout_height)
)

# Export as STL
result.val().exportStl("ToT.stl")