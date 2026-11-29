import cadquery as cq

# Step 1: Sketch the outer circle (diameter 1.5 units) on the XY plane
result = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    # Step 2: Extrude the circle upward to a height of 0.381001 units
    .extrude(0.381001)
)

# Step 3: Sketch the inner hole (diameter 0.060198 units) at the center of the top face and cut through
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(0.060198 / 2)
    .cutBlind(-0.381001)
)

# Export the result to STL
result.val().exportStl("MCTS.stl")