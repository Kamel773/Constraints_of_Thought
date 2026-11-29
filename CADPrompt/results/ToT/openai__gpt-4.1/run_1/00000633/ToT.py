import cadquery as cq

# Dimensions
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512

# Create rectangular block
block = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Cut circular hole in the center
result = (
    block
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("ToT.stl")