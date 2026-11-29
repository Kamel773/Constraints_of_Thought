from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units by 0.0075 units, centered at the origin of the coordinate system.
rect = cq.Workplane("XY").rect(0.75, 0.0075, centered=True)

# Step 2: Extrude the sketched rectangle to a height of 0.075 units to form the rectangular prism.
prism = rect.extrude(0.075)

# Step 3 & 4: Position the resulting prism such that its center aligns with the origin of the coordinate system.
# Since we used centered=True when creating the rectangle, the prism is already centered.
result = prism

# Save the output as an STL file
result.val().exportStl("MCTS.stl")