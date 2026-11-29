from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.681818 units to create the base of the cylinder.
result = cq.Workplane("XY").circle(0.340909, forConstruction=False)

# Step 2: Extrude the sketched circle to a height of 0.681818 units to form the initial cylindrical shape.
result = result.extrude(0.681818)

# Step 3: Sketch a circle with a diameter of 1.5 units near the top of the existing cylinder.
result = result.faces("<Z").workplane().circle(0.75, forConstruction=False)

# Step 4: Extrude the larger circle to a height of 0.252273 units to form the additional cylindrical segment.
result = result.extrude(0.252273)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")