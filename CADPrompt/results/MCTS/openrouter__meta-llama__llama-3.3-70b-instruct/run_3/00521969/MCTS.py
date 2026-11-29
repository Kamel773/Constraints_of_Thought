from cadquery import cq

# Step 1: Sketch a square with a length of 0.74999 units and a width of 0.73843 units as the base shape.
result = cq.Workplane("XY").rect(0.74999, 0.73843)

# Step 2: Extrude the square to a height of 0.11078 units.
result = result.extrude(0.11078)

# Step 3: Apply a fillet of 0.038 units to the edges of the extruded square to create a rounded square shape.
result = result.fillet(0.038)

# Step 4: Verify the dimensions and geometry of the extruded rounded square to ensure it matches the specified requirements.
# This step is not necessary in the code as it's a verification step, but we can add a print statement to verify the dimensions.
print("Dimensions:", result.val().BoundingBox().xmin, result.val().BoundingBox().xmax, result.val().BoundingBox().ymin, result.val().BoundingBox().ymax, result.val().BoundingBox().zmin, result.val().BoundingBox().zmax)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")