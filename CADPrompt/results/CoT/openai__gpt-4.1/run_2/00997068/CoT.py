import cadquery as cq

# Dimensions
length = 0.00875      # X (long side)
width = 0.74801       # Y
height = 0.03125      # Z (extrude)

# Cutout dimensions
cutout_width = 0.1625     # along X (horizontal)
cutout_height = 0.0125    # along Y (vertical)
cutout_offset_x = 0.01875 # from left edge (along X)
cutout_offset_y = 0       # flush with bottom edge (along Y)

# 1. Create the base solid
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Create the cutout position (bottom right means along the bottom edge, but '0.01875 units from the left edge')
# The cutout is placed at (X, Y) = (cutout_offset_x, -(width/2) + cutout_height/2)
# Since the rectangle is centered at (0,0), left edge is at -length/2, bottom edge is at -width/2
cutout_center_x = -length/2 + cutout_offset_x + cutout_width/2
cutout_center_y = -width/2 + cutout_height/2

result = (
    result.faces('>Z')
    .workplane(origin=(0,0,height/2))
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_width, cutout_height)
    .cutBlind(-height)
)

# 3. Export to STL
result.val().exportStl("CoT.stl")
