import cadquery as cq

# Base rectangle dimensions
length = 0.00875    # X direction
width = 0.74801     # Y direction
height = 0.03125    # Z direction

# Cutout dimensions and position
cutout_width = 0.1625   # X direction (width of cutout)
cutout_height = 0.0125  # Y direction (height of cutout)
cutout_offset = 0.01875 # X position from left edge

# Create the base solid
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate cutout center position:
# The base rectangle is centered at (0, 0). So, for the cutout:
# X center = -length/2 + cutout_offset + cutout_width/2
# Y center = -width/2 + cutout_height/2 (towards bottom edge)
cutout_x = -length/2 + cutout_offset + cutout_width/2
cutout_y = -width/2 + cutout_height/2

# Cut the rectangle
result = (
    result.cut(
        cq.Workplane("XY")
        .center(cutout_x, cutout_y)
        .rect(cutout_width, cutout_height)
        .extrude(height + 1e-3)  # Make sure cutout passes all the way through
    )
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
