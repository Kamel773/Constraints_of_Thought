import cadquery as cq

# Step 1: Sketch a circle with a diameter of 1.5 units on the base plane
result = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.113636)
)

# Step 2 & 3: Cut a central hole with a diameter of 0.738636 units through the cylinder
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.738636)
)

# Export as STL
result.val().exportStl("MCTS.stl")