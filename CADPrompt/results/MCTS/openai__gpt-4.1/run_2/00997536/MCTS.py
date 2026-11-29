import cadquery as cq

# Step 1: Sketch a circle with a diameter of 0.988192 units on the XY plane
cylinder = (
    cq.Workplane("XY")
    .circle(0.988192 / 2)
    .extrude(0.75)
)

# Step 2 & 3: Sketch a regular octagon with a diameter of 0.79436 units centered on the top face, then cut through
# Note: The 'polygon' method requires the circumcircle diameter (distance from center to a vertex times 2), which matches the description
cylinder_with_hole = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .polygon(8, 0.79436)
    .cutBlind(-0.75)
)

# Export to STL
cylinder_with_hole.val().exportStl("MCTS.stl")