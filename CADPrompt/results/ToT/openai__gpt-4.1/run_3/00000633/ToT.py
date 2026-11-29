import cadquery as cq

# Dimensions
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512

# Create the rectangular block
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    # Add the circular hole in the center
    .faces("+Z").workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")