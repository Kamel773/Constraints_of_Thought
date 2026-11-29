import cadquery as cq

# Dimensions
length = 0.475652
width_base = 0.049547
width_top = 0.198188
height = 0.317101

# 1. Sketch and extrude the base rectangle
result = (
    cq.Workplane("XY")
    .rect(length, width_base)
    .extrude(height)
)

# 2. Sketch and extrude the top rectangle, centered on the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(length, width_top)
    .extrude(height)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")