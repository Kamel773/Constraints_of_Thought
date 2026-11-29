import cadquery as cq

# Define block dimensions
length = 0.75
width = 0.1875
height = 0.00391

# Hole parameters
hole_diameter = 0.12512

# Create the rectangular block
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    # Centered at origin by default
    .faces(">Z")
    .workplane(centerOption='CenterOfBoundBox')
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT.stl")