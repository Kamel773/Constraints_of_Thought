import cadquery as cq

# Create the base circle (outer diameter) on the XY plane
result = (
    cq.Workplane("XY")
    .circle(0.75 / 2)
    .extrude(1.5, direction=(1, 0, 0))  # Extrude along the X axis for horizontal orientation
)

# Cut the inner hole (concentric, same origin)
result = (
    result
    .faces("<X")  # Select the start face (at X=0)
    .workplane(centerOption="CenterOfMass")
    .circle(0.3125 / 2)
    .cutThruAll()
)

# Export the result as STL
result.val().exportStl("MCTS.stl")