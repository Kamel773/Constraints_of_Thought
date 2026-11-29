from cadquery import cq

# Step 1: Sketch a square in the X-Y plane with dimensions 0.75 units by 0.75 units
result = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the square along the Z-axis to a height of 0.25 units
result = result.extrude(0.25)

# Step 3: Determine the dimensions of the smaller square
small_width = 0.75 * (1/5)
small_height = 0.75 * (1/5)

# Step 4: Sketch the smaller square at the top-right corner of the original square
small_square = cq.Workplane("XY").rect(small_width, small_height).translate((0.75 - small_width, 0.75 - small_height))

# Step 5: Negatively extrude the smaller square by 0.5 units
cutout = small_square.extrude(-0.5)
result = result.cut(cutout)

# Export the result as an STL file
result.val().exportStl("Const.stl")