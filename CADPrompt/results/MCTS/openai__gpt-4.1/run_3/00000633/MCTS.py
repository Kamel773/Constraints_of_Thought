import cadquery as cq

# Parameters
length = 0.75
width = 0.1875
height = 0.00391
hole_dia = 0.12512

# 1. Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# 2. Cut central hole on the top face
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("MCTS.stl")