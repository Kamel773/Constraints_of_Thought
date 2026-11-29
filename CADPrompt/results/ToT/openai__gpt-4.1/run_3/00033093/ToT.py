import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
dia = 0.072899
radius = dia / 2

# Hole positions (relative to bottom left corner)
hole1_x = 0.252909  # From left edge
hole2_x = length - 0.127776  # From left edge (right edge offset)
hole_y = width - 0.595655  # From bottom edge (since origin is at lower left)

# Create the plate
plate = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Cut two holes through the plate (parallel, symmetric, offset)
plate = (
    plate
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([
        (hole1_x - length/2, hole_y - width/2),
        (hole2_x - length/2, hole_y - width/2)
    ])
    .hole(dia)
)

# Export as STL
plate.val().exportStl("ToT.stl")