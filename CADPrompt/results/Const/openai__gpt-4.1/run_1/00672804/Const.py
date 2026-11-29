import cadquery as cq

# Define parameters
length = 1.5
width = 1.5
extrude_height = 0.1125
hole_diameter = 0.15

# Step 1: Sketch the square base
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(extrude_height)
)

# Step 2: Create a through hole at the center of the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export the result as STL
result.val().exportStl("Const.stl")