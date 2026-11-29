from cadquery import cq

# Step 1: Sketch a square with dimensions 0.307377 units by 0.307377 units on the X-Z plane.
base = cq.Workplane("XZ").rect(0.307377, 0.307377)

# Step 2: Extrude the square base by 0.012295 units along the Y-axis to create the base of the pillar.
base = base.extrude(0.012295)

# Step 3: Sketch a smaller rectangle centered at the same location as the square base, with dimensions 0.307377 units by 0.184426 units on the X-Z plane.
main_body = cq.Workplane("XZ").rect(0.307377, 0.184426)

# Extrude the smaller rectangle by 0.737705 units along the Y-axis to form the main body of the pillar.
main_body = main_body.extrude(0.737705)

# Combine the base and the main body to form the pillar.
pillar = base.union(main_body)

# Save the output as an STL file.
pillar.val().exportStl("MCTS.stl")