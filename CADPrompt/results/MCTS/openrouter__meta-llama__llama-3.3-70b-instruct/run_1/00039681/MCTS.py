from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.332143 units to represent the cross-section of the first half of the pipe.
pipe1 = cq.Workplane("XY").circle(0.1660715).extrude(0.281785)

# Step 2: Extrude the sketched circle to a height of 0.281785 units to form the first half of the pipe.
pipe1 = pipe1.faces("<Z").workplane().circle(0.1660715).extrude(0.039)

# Step 3: Sketch a circle with a diameter of 0.728571 units at the end of the previously extruded pipe to represent the cross-section of the second half of the pipe.
pipe2 = pipe1.faces("<Z").workplane().circle(0.3642855).extrude(0.321568)

# Combine the two pipes
result = pipe2

# Save the result as an STL file
result.val().exportStl("MCTS.stl")