import cadquery as cq

# Dimensions
length = 0.75        # X
width = 0.1875       # Y
height = 0.00391     # Z
hole_dia = 0.12512   # Diameter of hole

# Create rectangular block
block = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Cut central hole
result = (
    block.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .hole(hole_dia)
)

# Export to STL
result.val().exportStl("CoT.stl")
