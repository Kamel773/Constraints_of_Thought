import cadquery as cq

# Dimensions
length = 1.09115
width = 1.5
block_height = 0.361568
cyl_diameter = 0.427203
cyl_height = 0.271176

# 1. Sketch rectangle and extrude block
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(block_height)
)

# 2. On top face, sketch centered circle and extrude cylinder
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")