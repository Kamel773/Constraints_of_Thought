import cadquery as cq

# Block dimensions
length = 0.75
width = 0.1875
height = 0.00391

# Hole parameters
hole_diameter = 0.12512

# Create the rectangular block
block = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Add a centered hole
result = (
    block
    .faces("+Z")
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")