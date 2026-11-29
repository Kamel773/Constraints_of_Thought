import cadquery as cq

# Dimensions
length = 0.75     # X direction (longer side)
width = 0.5       # Y direction
height = 0.375    # Z direction
semi_diam = 0.5357
semi_radius = semi_diam / 2

# 1. Create the rectangular base
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Create the semi-circular cutout on the +X face, centered vertically (Y)
# On the +X face, create a workplane centered at the face
result = (
    result.faces(">X")         # Remove the space between '>' and 'X'
    .workplane(centerOption="CenterOfMass")   # Use valid option for centerOption
    .center(0, 0)
    .moveTo(0, 0)
    .lineTo(0, semi_radius)
    .radiusArc((0, -semi_radius), -semi_radius)
    .lineTo(0, 0)
    .close()
    .cutBlind(-length)  # extrude negatively in -X direction, through the part
)

# Export to STL
result.val().exportStl("CoT.stl")
