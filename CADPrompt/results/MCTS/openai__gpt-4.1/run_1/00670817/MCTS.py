import cadquery as cq

# Step 1: Sketch a circle with a diameter of 1.5 units on the XY plane
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.113636)
)

# Step 2 & 3: Cut a central hole (diameter 0.738636 units) through the cylinder
total_height = 0.113636
cylinder = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(0.738636, depth=total_height)
)

# Export as STL
cylinder.val().exportStl("MCTS.stl")