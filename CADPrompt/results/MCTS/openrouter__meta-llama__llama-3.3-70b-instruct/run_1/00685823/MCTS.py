from cadquery import cq

# Step 1: Sketch a square with dimensions of length 0.668421 units and width 0.334211 units.
result = cq.Workplane("XY").rect(0.668421, 0.334211)

# Step 2: Extrude the sketch to a height of 0.668421 units to form the 3D object.
result = result.extrude(0.668421)

# Step 3: Create a circular cutout with a diameter of 0.2625 units at the top-right corner of the 3D object.
result = result.faces("<Z").hole(0.13125)

# Step 4: Fillet the edges of the 3D object.
result = result.edges('">0.405921"').fillet(0.13125)
result = result.edges('">0.071711"').fillet(0.13125)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")