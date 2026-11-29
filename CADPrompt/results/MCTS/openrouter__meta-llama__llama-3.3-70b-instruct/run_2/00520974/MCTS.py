from cadquery import cq

# Step 1: Sketch a square with each side measuring 0.25 units on the X-Y plane
result = cq.Workplane("XY").rect(0.25, 0.25)

# Step 2: Extrude the square sketch to a length of 0.5 units along the Z-axis
result = result.extrude(0.5)

# Step 3: Position the extruded square at the desired location and orientation in the 3D space
# For simplicity, we'll place it at the origin (0, 0, 0)
result = result.translate((0, 0, 0))

# Export the result as an STL file
result.val().exportStl("MCTS.stl")