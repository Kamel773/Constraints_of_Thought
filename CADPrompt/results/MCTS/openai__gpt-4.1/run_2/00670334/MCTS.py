import cadquery as cq

# 1. Sketch rectangle on base plane
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875

result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Cut center hole in the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("MCTS.stl")