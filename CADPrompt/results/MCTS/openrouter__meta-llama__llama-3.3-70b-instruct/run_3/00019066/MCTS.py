from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.345 units and a width of 0.0024 units as the base of the model.
result = cq.Workplane("XY").rect(0.345, 0.0024)

# Step 2: Extrude the sketched rectangle to a thickness of 0.0024 units to create the base of the model.
result = result.extrude(0.0024)

# Step 3: Create a small rectangular rod at one corner of the extruded rectangle with dimensions 0.00375 units by 0.75 units by 0.0075 units, pointing upwards, using an extrusion or a 3D primitive.
result = result.faces("<Z").workplane().rect(0.00375, 0.75).extrude(0.0075)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")