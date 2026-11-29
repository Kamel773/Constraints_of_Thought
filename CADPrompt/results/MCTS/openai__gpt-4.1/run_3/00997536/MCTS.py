import cadquery as cq

# Step 1: Sketch a circle with a diameter of 0.988192 units on the XY plane
cylinder = (
    cq.Workplane("XY")
    .circle(0.988192 / 2)
    .extrude(0.75)
)

# Step 2 and 3: Sketch a regular octagon on the top face and cut through the cylinder
# The octagon's 'diameter' is interpreted as the distance across flats (inscribed circle diameter)
result = (
    cylinder
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .polygon(8, 0.79436)
    .cutThruAll()
)

# Export the result as STL
result.val().exportStl("MCTS.stl")