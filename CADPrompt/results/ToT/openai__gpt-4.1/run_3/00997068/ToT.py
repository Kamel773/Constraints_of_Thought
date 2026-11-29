import cadquery as cq

# Main rectangle dimensions
length = 0.00875   # X (short side)
width = 0.74801    # Y (long side)
height = 0.03125   # Z (thickness)

# Cutout dimensions
cutout_width = 0.1625   # along Y (width)
cutout_length = 0.00875 / 4   # approx 1/4th the length (along X)
cutout_height = 0.0125  # depth in Z
cutout_offset_x = 0.01875  # distance from left edge (along X)
cutout_offset_y = width - cutout_width  # bottom right, so from bottom, move up by (width - cutout_width)

# Create the base box
part = cq.Workplane("XY").box(length, width, height, centered=(False, False, False))

# Make the cutout
part = (
    part.faces(">Z")
    .workplane(origin=(0,0,height))
    .transformed(offset=(cutout_offset_x, cutout_offset_y, 0))
    .rect(length, cutout_width, centered=(False, False))
    .cutBlind(-cutout_height)
)

# Export to STL
part.val().exportStl("ToT.stl")