from cadquery import Assembly, cq

# Step 1: Create a cylinder with specified dimensions
result = cq.Workplane('XY').circle(0.340909).extrude(0.681818)

# Step 2: Extrude the cylinder to form a 3D shape (already done in step 1)

# Step 3: Create a circle with a larger diameter near the top of the cylinder
circle = cq.Workplane('XY').circle(0.75).translate((0, 0, 0.681818 - 0.1))

# Step 4: Extrude the circle to form another cylindrical segment
cylinder2 = circle.extrude(0.252273)

# Combine the two cylinders
result = result.union(cylinder2)

# Export the result as an STL file
result.val().exportStl("Const.stl")