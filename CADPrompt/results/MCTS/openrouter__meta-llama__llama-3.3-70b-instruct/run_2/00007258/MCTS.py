from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.19091units by 0.01705 units, centered at the origin in the X-Y plane.
rect = cq.Workplane("XY").rect(0.19091, 0.01705, centered=True)

# Step 2: Extrude the sketched rectangle to a height of0.75 units to form the rectangular prism.
prism = rect.extrude(0.75)

# Step 3: Position the resulting prism such that its center aligns with the origin in the 3D space, if necessary, by applying a translation or adjustment to its coordinates.
# Since we used centered=True when creating the rectangle, the prism is already centered.

# Step 4: Verify the final position and dimensions of the rectangular prism to ensure it matches the specified requirements.
# This step is not necessary in code as it's a verification step, but we can print out the dimensions for confirmation.
bb = prism.val().BoundingBox()
print("Prism dimensions:", bb.xlen, bb.ylen, bb.zlen)

# Save the output as an STL file
prism.val().exportStl("MCTS.stl")