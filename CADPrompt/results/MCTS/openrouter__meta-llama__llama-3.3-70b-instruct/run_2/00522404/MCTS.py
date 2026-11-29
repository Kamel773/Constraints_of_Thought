from cadquery import cq

# Step 1: Sketch a square with dimensions 0.307377 units by 0.307377 units on the X-Z plane to create the base of the pillar.
result = cq.Workplane("XZ").rect(0.307377, 0.307377)

# Step 2: Extrude the square base by 0.012295 units along the Y-axis to create the foundation of the pillar.
result = result.extrude(0.012295)

# Step 3: Sketch a smaller rectangle centered at the same location as the square base, with dimensions 0.307377 units by 0.184426 units, to create the outline for the main body of the pillar.
result = result.faces("<Y").workplane().rect(0.307377, 0.184426).extrude(0.737705)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")