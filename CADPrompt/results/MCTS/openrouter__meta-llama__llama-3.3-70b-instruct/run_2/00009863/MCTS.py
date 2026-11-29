from cadquery import cq

# Step 1: Sketch a rectangle on the XY plane with length 1.5 units and width 0.83721 units, centered at the origin.
rect = cq.Workplane("XY").rect(1.5, 0.83721, centered=True)

# Step 2: Extrude the sketched rectangle to a height of 0.07849 units to create the rectangular prism.
prism = rect.extrude(0.07849)

# Step 3: Position the resulting rectangular prism such that its base remains centered on the origin in the XY plane.
# This step is implicitly handled by the centered=True argument in the rect method.

# Step 4: Confirm the rectangular prism is correctly sized and positioned as specified.
# This step is a verification step and does not require code. The resulting prism should have the correct dimensions and position.

# Save the output as an STL file
result = prism.val()
result.exportStl("MCTS.stl")