import cadquery as cq

# Step 1: Sketch a square with sides of 1.5 units on the XY plane
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    .extrude(0.1125)  # Step 2: Extrude the square to a height of 0.1125 units
)

# Step 3: Sketch a circle with a diameter of 0.15 units at the center of the top face, and cut it to create a hole
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(0.15)
)

# Export as STL
result.val().exportStl("MCTS.stl")