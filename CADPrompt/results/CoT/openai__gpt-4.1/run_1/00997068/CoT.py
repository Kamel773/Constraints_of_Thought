import cadquery as cq

# Dimensions
length = 0.00875      # X direction (short side)
width = 0.74801       # Y direction (long side)
height = 0.03125      # Z direction (thickness)

# Cutout dimensions
cutout_width = 0.1625   # along Y (width)
cutout_height = 0.0125  # along X (length)
cutout_offset_x = 0.01875  # distance from left edge (along X)

# Create the base box
base = cq.Workplane("XY").box(length, width, height, centered=(False, False, False))

# Position for the cutout
# The cutout should be on the bottom right (assuming origin at lower left corner),
# starting at (cutout_offset_x, width - cutout_width)

cutout = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .transformed(offset=(cutout_offset_x, width - cutout_width, 0))
    .rect(cutout_height, cutout_width, centered=(False, False))
    .extrude(height + 1e-4)  # slightly more than height to ensure through cut
)

# Subtract the cutout
result = base.cut(cutout)

# Export as STL
result.val().exportStl("CoT.stl")
