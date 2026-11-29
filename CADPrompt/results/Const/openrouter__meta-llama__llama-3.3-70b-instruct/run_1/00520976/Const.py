from cadquery import cq

# Create a square base plate in the X-Y plane with specified dimensions.
result = cq.Workplane("XY").rect(0.75, 0.75)

# Extrude the square base plate along the Z-axis to the specified height.
result = result.extrude(0.25)

# Determine the dimensions of the smaller square based on the original square's size.
small_width = 0.75 * (1/5)
small_height = 0.75 * (1/5)

# Position the smaller square at the top-right corner of the original square.
small_square = cq.Workplane("XY").rect(small_width, small_height).translate((0.75 - small_width, 0.75 - small_height, 0.25))

# Negatively extrude the smaller square to create the effect of a missing chunk.
small_square = small_square.extrude(-0.5)

# Subtract the smaller square from the original square to create the final object.
result = result.cut(small_square)

# Save the result as an STL file.
result.val().exportStl("Const.stl")