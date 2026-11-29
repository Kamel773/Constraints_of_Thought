from cadquery import cq

# Step 1: Sketch a square with a length and width of 0.02812 units on the X-Y plane.
result = cq.Workplane("XY").rect(0.02812, 0.02812)

# Step 2: Extrude the square sketch 0.75 units along the Z-axis to create a 3D solid.
result = result.extrude(0.75)

# Step 3: Position the extruded solid at the desired coordinates in the 3D space.
# For this example, we'll place it at the origin (0, 0, 0)
result = result.translate((0, 0, 0))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")