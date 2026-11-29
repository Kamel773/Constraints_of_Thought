import cadquery as cq

# Dimensions
length = 1.5
width = 1.5
height = 0.1125
hole_diameter = 0.15

# Create square base
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Add a hole in the center
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("ToT.stl")