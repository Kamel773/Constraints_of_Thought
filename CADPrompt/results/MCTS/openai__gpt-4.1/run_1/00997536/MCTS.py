import cadquery as cq

# Step 1: Sketch a circle with a diameter of 0.988192 units on the XY plane
cylinder = (
    cq.Workplane("XY")
    .circle(0.988192 / 2)
    .extrude(0.75)  # Step 2: Extrude the circle to form the cylinder
)

# Step 3: Sketch a regular octagon with a diameter of 0.79436 units centered on the top face of the cylinder
# The 'polygon' method takes the circumscribed diameter
result = (
    cylinder.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .polygon(8, 0.79436)
    .cutBlind(-0.75)  # Cut through the entire height to create the octagonal hole
)

# Export as STL
result.val().exportStl("MCTS.stl")