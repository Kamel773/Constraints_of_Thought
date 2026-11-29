import cadquery as cq

# Dimensions
length = 0.75
width = 0.1875
height = 0.00391
hole_diameter = 0.12512

# Create block
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    .faces(">Z")
    .workplane(centerOption='CenterOfBoundBox')
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")