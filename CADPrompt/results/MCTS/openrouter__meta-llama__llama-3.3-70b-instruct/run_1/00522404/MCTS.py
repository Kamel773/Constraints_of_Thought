from cadquery import cq

# Step 1: Sketch a square with dimensions 0.307377 units by 0.307377 units on the X-Z plane.
result = cq.Workplane("XZ").rect(0.307377, 0.307377)

# Step 2: Extrude the square base by 0.012295 units along the Y-axis to create the base of the pillar.
result = result.extrude(0.012295)

# Step 3: Sketch a smaller rectangle centered at the same location as the square, with dimensions 0.307377 units by 0.184426 units on the X-Z plane.
smaller_rect = cq.Workplane("XZ").rect(0.307377, 0.184426)

# Step 4: Extrude the smaller rectangle by 0.737705 units along the Y-axis to form the main body of the pillar.
smaller_rect = smaller_rect.extrude(0.737705)

# Combine the two parts
result = result.union(smaller_rect)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")