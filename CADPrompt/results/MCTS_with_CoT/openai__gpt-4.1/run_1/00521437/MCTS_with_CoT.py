import cadquery as cq
# Base rectangle dimensions
length = 0.03547
width = 1.27689
height = 0.14188

# Hole rectangle dimensions
hole_length = 0.03547
hole_width = 0.5677508
hole_height = 0.094585

gap = 0.047292

# Calculate positions for the two holes (along Y axis, centered on X)
# Total occupied width by holes and gap: (2*hole_width + gap)
holes_and_gap = 2 * hole_width + gap
# Plate width = width
# Edge clearance = (width - holes_and_gap) / 2
edge_clearance = (width - holes_and_gap) / 2

# Y positions of the two holes (center of each hole, relative to plate center)
hole1_y = - (gap / 2 + hole_width / 2)
hole2_y = (gap / 2 + hole_width / 2)

# Start modeling
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Cut the two rectangular holes from the top face
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, hole1_y)
    .rect(hole_length, hole_width)
    .center(0, hole2_y - hole1_y)
    .rect(hole_length, hole_width)
    .cutBlind(-hole_height)
)

# Center the part in X and Z, offset in Y by 0.111555 units
# The initial box is centered at (0,0,0), so we move in Y and Z
# For Z, since extrude starts at z=0, center at z = -height/2
result = result.translate((0, 0.111555, -height/2))

result.val().exportStl("MCTS_with_CoT.stl")