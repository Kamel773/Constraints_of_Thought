import cadquery as cq

# Parameters
length = 0.75       # X
width = 0.5         # Y
height = 0.375      # Z
semi_diameter = 0.5357
semi_radius = semi_diameter / 2

# 1. Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Semi-circular cutout on one of the long side faces (+X face)
# To avoid the error, ensure the arc's radius and endpoints are consistent:
# The distance between (-semi_radius,0) and (+semi_radius,0) is 2*semi_radius, which matches the diameter.
# For radiusArc, the endpoint must be within the arc of the given radius.
# Here, we'll draw the arc from (0, -semi_radius) to (0, +semi_radius) at the center of the face.
# We'll then close the shape and cut through the body.

# Place the semicircle vertically centered on the face
result = (
    result.faces("+X")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .move(0, 0)  # Start at the center of the face
    .move(0, -semi_radius)  # Move to the bottom of the semicircle
    .radiusArc((0, semi_radius), semi_radius)  # Draw semicircle upwards
    .close()
    .cutBlind(-length)  # Cut into the block adequately
)

# Export STL
result.val().exportStl("MCTS.stl")