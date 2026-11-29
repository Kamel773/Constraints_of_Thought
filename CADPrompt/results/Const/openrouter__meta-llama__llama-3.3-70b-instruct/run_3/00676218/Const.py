from cadquery import cq

# Step 1: Create a sketch of the larger square
larger_square = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the larger square to create the base
larger_square = larger_square.extrude(0.023438)

# Step 3: Calculate the dimensions of the smaller square
smaller_side_length = 1.5 - 2 * 0.05625

# Step 4: Create a sketch of the smaller square centered at the same position as the larger square
smaller_square = cq.Workplane("XY").rect(smaller_side_length, smaller_side_length)

# Step 5: Extrude the smaller square by the same height as the larger square
smaller_square = smaller_square.extrude(0.023438)

# Step 6: Combine the two extruded squares to form the final object
combined_object = larger_square.union(smaller_square)

# Export the final object as an STL file
combined_object.val().exportStl("Const.stl")