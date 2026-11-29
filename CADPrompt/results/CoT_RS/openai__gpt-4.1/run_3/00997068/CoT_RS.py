import cadquery as cq

# Main block dimensions
length = 0.00875    # X (short side)
width = 0.74801     # Y
height = 0.03125    # Z

# Cutout dimensions
cutout_width = 0.1625    # X direction (left-right)
cutout_height = 0.0125   # Y direction (front-back)
cutout_depth = height    # Full depth cut (Z)

# Cutout position (from left edge)
cutout_offset_x = 0.01875  # Distance from left edge (X)
cutout_offset_y = 0        # At bottom edge (Y)

# Create the base box
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
)

# Calculate cutout center position (relative to part center)
# For box centered at (0, 0) in XY, bottom left corner is:
# X: -length/2, Y: -width/2
# Cutout center X: -length/2 + cutout_offset_x + cutout_width/2
# Cutout center Y: -width/2 + cutout_height/2
cutout_center_x = -length/2 + cutout_offset_x + cutout_width/2
cutout_center_y = -width/2 + cutout_height/2

# Make the cutout
result = (
    result
    .faces('>Z').workplane(origin=(0,0,height))
    .transformed(offset=(cutout_center_x, cutout_center_y, 0))
    .rect(cutout_width, cutout_height, centered=True)
    .cutBlind(-cutout_depth)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")