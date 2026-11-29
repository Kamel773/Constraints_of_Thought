from cadquery import cq

# Step 1: Create a square-shaped base plate with specific dimensions.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the square base plate to a specified height.
result = result.extrude(0.1125)

# Step 3: Create a small hole in the center of the square with a specified diameter.
hole = cq.Workplane("XY").circle(0.15 / 2).extrude(0.1125)

# Step 4: Combine the square base plate and the hole using a Boolean subtraction operation.
result = result.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")