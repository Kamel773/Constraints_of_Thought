import cadquery as cq

# Base rectangle dimensions
length = 0.00875  # X direction (short direction)
width = 0.74801   # Y direction (long direction)
height = 0.03125  # Z direction (extrusion)

# Cutout dimensions
cutout_width = 0.1625  # along Y direction
cutout_height = 0.0125  # along X direction
cutout_depth = height + 0.001  # ensure through cut
cutout_offset_x = 0.01875  # from left (short side, X direction)

# Create base rectangle
base = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Position cutout: The workplane origin is at the center of the rectangle
# So, left edge X = -length/2
cutout_center_x = -length/2 + cutout_offset_x + cutout_height/2
# For the bottom right, let's put it near the bottom edge (Y = -width/2)
cutout_center_y = -width/2 + cutout_width/2

result = (
    base
    .faces("<Z")  # select bottom face
    .workplane(centerOption="CenterOfMass")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_height, cutout_width)
    .cutBlind(-cutout_depth)
)

# Export as STL
result.val().exportStl("ToT.stl")