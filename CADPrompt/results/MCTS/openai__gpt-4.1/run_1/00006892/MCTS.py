import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
# Semi-circle diameter calculation: 1.701232
semi_diameter = 1.701232
semi_radius = semi_diameter / 2

# Create base rectangular prism
prism = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# The semi-circular cutout will be made from the long face.
# Let's pick the -Y face (one of the longer faces)
# Center of the long face is at Y = -width/2, Z = height/2
# The flat edge of the semi-circle should be flush with this face

# To ensure the semi-circle fully cuts through the prism, we'll extrude the cutout in +Y direction
# We'll position the center of the semi-circle at (0, -width/2, height/2),
# with the flat edge aligned with the face at Y = -width/2.

cutout = (
    cq.Workplane("XZ")
    .workplane(offset=-width/2)
    .center(0, height/2)
    .moveTo(0, 0)  # Center of semi-circle
    .radiusArc((semi_radius, 0), semi_radius)  # Draw the semi-circle rightwards
    .lineTo(-semi_radius, 0)  # Back to the other end of the diameter
    .close()
    .extrude(width + 2*0.1, both=True)  # Extrude enough to pass through the prism
)

# Subtract the semi-circular cutout from the prism
result = prism.cut(cutout)

# Export to STL
result.val().exportStl("MCTS.stl")