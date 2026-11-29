import cadquery as cq

# Step 1: Sketch the outer circle (diameter 1.5 units) on the XY plane
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)
    .extrude(0.381001)
)

# Step 2: Sketch the inner hole (diameter 0.060198 units) at the center of the top face and cut through
cylinder_with_hole = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(0.060198 / 2)
    .cutBlind(-0.381001)
)

# Export as STL
cylinder_with_hole.val().exportStl("MCTS.stl")