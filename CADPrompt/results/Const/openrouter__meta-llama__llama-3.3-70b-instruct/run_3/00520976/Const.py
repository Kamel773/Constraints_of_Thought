from cadquery import cq

# Step 1: Create a square base in the X-Y plane with dimensions 0.75 units by 0.75 units.
result = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the square base along the Z-axis to a height of 0.25 units.
result = result.extrude(0.25)

# Step 3: Determine the dimensions of the smaller square, which is 1/5th the size of the original square.
smaller_width = 0.75 * 0.2
smaller_height = 0.75 * 0.2

# Step 4: Position the smaller square at the top-right corner of the original square, ensuring their top-right corners touch.
smaller_square = cq.Workplane("XY").rect(smaller_width, smaller_height).translate((0.75 - smaller_width, 0.75 - smaller_height, 0.25))

# Step 5: Negatively extrude the smaller square by 0.5 units to create the effect of a missing chunk.
result = result.cut(smaller_square.extrude(-0.5))

# Export the result as an STL file
result.val().exportStl("Const.stl")