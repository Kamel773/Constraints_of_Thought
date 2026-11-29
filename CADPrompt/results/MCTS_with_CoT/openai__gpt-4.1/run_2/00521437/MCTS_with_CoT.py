import cadquery as cq

# Base rectangle dimensions
base_length = 0.03547
base_width = 1.27689
base_height = 0.14188

# Hole rectangle dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

# Padding between holes
hole_padding = 0.047292

# Offsets for translation
y_offset = 0.111555

# Calculate y-positions for the centers of the two holes
# The holes are symmetric about the X axis (since the plate is thin in X)
# Arrange along Y so they are spaced by hole_padding, not touching each other or plate edges

total_holes_width = 2 * hole_width + hole_padding
remaining_width = base_width - total_holes_width
edge_clearance = remaining_width / 2

# y-centers of the two holes
hole1_y = -(hole_width / 2 + hole_padding / 2)
hole2_y =  (hole_width / 2 + hole_padding / 2)

# Actually, the holes should be centered symmetrically about Y=0, so arrange them accordingly
hole_y_centers = [-(hole_width/2 + hole_padding/2), (hole_width/2 + hole_padding/2)]

# Create base plate
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Cut the two holes
for y_center in hole_y_centers:
    result = (
        result.faces(">Z")
        .workplane(centerOption="CenterOfMass")
        .center(0, y_center)
        .rect(hole_length, hole_width)
        .cutBlind(-hole_height)
    )

# Center the part in z (so the plate is centered vertically)
# By default, extrude is upwards from Z=0. So shift by -base_height/2
# Also apply the y offset
result = result.translate((0, y_offset, -base_height/2))

# Export
result.val().exportStl("MCTS_with_CoT.stl")