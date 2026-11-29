import cadquery as cq

# Dimensions for the main rectangle
length = 0.00875  # X direction
width = 0.74801   # Y direction
height = 0.03125  # Z direction

# Dimensions for the cutout
cutout_width = 0.1625   # X direction
cutout_height = 0.0125  # Y direction
cutout_offset = 0.01875 # Distance from the left edge (X direction)

# Create the base rectangular solid
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate cutout position:
# The cutout is positioned 0.01875 units from the left edge (along X), and towards the bottom right (Y = -(width/2) + (cutout_height/2)),
# so it is flush with the bottom edge and inset from the left edge.
# Since the rectangle is centered at (0,0), the bottom left corner is at (-length/2, -width/2)

cutout_x = -length/2 + cutout_offset + cutout_width/2
cutout_y = -width/2 + cutout_height/2

# Cut the small rectangle
result = (
    base.cut(
        cq.Workplane("XY")
        .center(cutout_x, cutout_y)
        .rect(cutout_width, cutout_height)
        .extrude(height)
    )
)

# Export to STL
result.val().exportStl("CoT_RS.stl")