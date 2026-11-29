import cadquery as cq

# Main rectangle dimensions
length = 0.03547  # X direction
width = 1.27689   # Y direction
height = 0.14188  # Z direction

# Hole rectangle dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585  # negative extrude

# Padding between holes
pad_between = 0.047292

# Calculate vertical positions for holes (centered on plate and spaced by pad_between)
holes_total_width = 2*hole_width + pad_between
center_y = 0  # We'll create at origin, then move later
y1 = -(pad_between/2 + hole_width/2)
y2 = (pad_between/2 + hole_width/2)

# Ensure holes do not touch edges
edge_pad = (width - holes_total_width)/2

# Create main plate
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Create two holes, symmetric along Y
for y_off in [y1, y2]:
    result = (
        result.faces('>Z').workplane(centerOption="CenterOfMass")
        .center(0, y_off)
        .rect(hole_length, hole_width)
        .cutBlind(-hole_height)
    )

# Translate part: center X, offset Y, center Z
offset_y = 0.111555
center_z = -height/2
result = result.translate((0, offset_y, center_z))

# Export as STL
result.val().exportStl("ToT.stl")