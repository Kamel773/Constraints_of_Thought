import cadquery as cq

# Create base cylinder
result = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.375)
)

# Cut out the small central hole
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.237219)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")