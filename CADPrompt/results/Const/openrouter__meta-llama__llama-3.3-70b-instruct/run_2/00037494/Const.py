from cadquery import cq

# Step 1: Create a sketch of a square in the X-Z plane
result = cq.Workplane("XZ").rect(0.23077, 0.23077)

# Step 2: Extrude the square along the Y-axis
result = result.extrude(0.75)

# Step 3: Create a sketch of a smaller square centered at the same point
smaller_square = cq.Workplane("XZ").rect(0.18462, 0.18462)

# Step 4: Extrude the smaller square negatively along the Y-axis
smaller_extrusion = smaller_square.extrude(-0.75)

# Step 5: Create a hole in the original extrusion
result = result.cut(smaller_extrusion)

# Export the result as an STL file
result.val().exportStl("Const.stl")