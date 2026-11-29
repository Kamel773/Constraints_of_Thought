import cadquery as cq

# Dimensions
length = 0.475652
width_bottom = 0.049547
width_top = 0.198188
height = 0.317101

# Create the bottom rectangle and extrude
bottom = (
    cq.Workplane("XY")
    .rect(length, width_bottom)
    .extrude(height)
)

# Create the top rectangle and extrude on top of the first
# Centered at the same position, so the top face is used as workplane
result = (
    bottom
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .rect(length, width_top)
    .extrude(height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
