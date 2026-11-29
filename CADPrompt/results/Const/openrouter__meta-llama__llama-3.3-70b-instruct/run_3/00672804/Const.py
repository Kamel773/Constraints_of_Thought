from cadquery import cq

# Step 1: Create a square base plate with specific dimensions.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the square base plate to a specified height.
result = result.extrude(0.1125)

# Step 3: Create a small hole in the center of the square.
hole = cq.Workplane("XY").circle(0.15 / 2).extrude(0.1125)

# Step 4: Subtract the hole from the extruded square to form the final object.
result = result.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")