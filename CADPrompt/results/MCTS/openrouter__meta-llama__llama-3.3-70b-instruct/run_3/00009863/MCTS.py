from cadquery import cq

# Step 1: Sketch a rectangle on the XY plane with a length of 1.5 units and a width of 0.83721 units, centered on the origin.
rect = cq.Workplane("XY").rect(1.5, 0.83721, centered=True)

# Step 2: Extrude the sketched rectangle to a height of 0.07849 units to form the rectangular prism.
prism = rect.extrude(0.07849)

# Step 3: Position the resulting prism such that its base remains centered on the origin in the XY plane.
# This is already achieved by using centered=True in the rect function

# Step 4: Verify that the rectangular prism is correctly created and positioned as specified, with accurate dimensions and centering on the origin.
# This can be done visually using a CAD viewer or by checking the dimensions of the resulting STL file

# Save the output as an STL file
result = prism.val()
result.exportStl("MCTS.stl")