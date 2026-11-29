from cadquery import cq

# Step 1: Create a square base with dimensions 1.5 by 1.5 units.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the square base to a height of 0.09375 units.
result = result.extrude(0.09375)

# Step 3: Define the dimensions of the right triangle to be cut out.
triangle_base = 1.125
triangle_height = 1.3125

# Step 4: Position the right triangle at the bottom-right corner of the square.
triangle = cq.Workplane("XY").moveTo(1.5 - triangle_base, 0).lineTo(1.5, triangle_height).close().extrude(0.09375)

# Step 5: Cut out the right triangle from the square.
result = result.cut(triangle)

# Save the result as an STL file
result.val().exportStl("Const.stl")