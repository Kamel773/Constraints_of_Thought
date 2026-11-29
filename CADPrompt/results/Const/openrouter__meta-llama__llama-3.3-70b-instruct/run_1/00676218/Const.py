from cadquery import cq

# Step 1: Create a sketch of the larger square with dimensions 1.5 units by 1.5 units
larger_square = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the larger square sketch to a height of 0.023438 units
larger_square_extrusion = larger_square.extrude(0.023438)

# Step 3: Calculate the dimensions of the smaller square by reducing the larger square's dimensions by a margin of 0.05625 units on each side
smaller_width = 1.5 - 2 * 0.05625
smaller_height = 1.5 - 2 * 0.05625

# Step 4: Create a sketch of the smaller square with the calculated dimensions, centered at the same position as the larger square
smaller_square = cq.Workplane("XY").rect(smaller_width, smaller_height)

# Step 5: Extrude the smaller square sketch to the same height of 0.023438 units
smaller_square_extrusion = smaller_square.extrude(0.023438)

# Step 6: Combine the two extruded squares to form the final object, with the smaller square on top of the larger square
result = larger_square_extrusion.union(smaller_square_extrusion.translate((0, 0, 0.023438)))

# Export the final object as an STL file
result.val().exportStl("Const.stl")