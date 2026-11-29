import cadquery as cq

# Step 1: Define parameters
length = 1.5
width = 1.5
extrude_height = 0.1125
hole_diameter = 0.15
hole_depth = extrude_height

# Step 2: Create the square base and extrude
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(extrude_height)
)

# Step 3: Create a hole at the center of the top face
result = (
    result.faces('>Z')  # Select the top face
    .workplane(centerOption='CenterOfBoundBox')
    .hole(hole_diameter, depth=hole_depth)
)

# Export the result as STL
result.val().exportStl("Const.stl")