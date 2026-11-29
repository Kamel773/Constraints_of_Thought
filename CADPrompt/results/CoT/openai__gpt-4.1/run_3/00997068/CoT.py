import cadquery as cq

# Dimensions
length = 0.00875   # X direction
width = 0.74801    # Y direction
height = 0.03125   # Z direction

# Cutout dimensions
cutout_width = 0.1625  # X direction
cutout_height = 0.0125 # Y direction (vertical height)
cutout_offset_x = 0.01875  # Offset from the left edge (X direction)
cutout_offset_y = 0  # Position at the bottom edge (Y direction)

# Create the base solid
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Position of the cutout (relative to center)
# The base rectangle is centered at (0,0)
# So, min X = -length/2, min Y = -width/2
cutout_center_x = -length/2 + cutout_offset_x + cutout_width/2
cutout_center_y = -width/2 + cutout_height/2  # Since cutout is at the bottom

# Add the rectangular cutout
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_width, cutout_height)
    .cutBlind(-height)
)

# Export as STL
result.val().exportStl("CoT.stl")