from cadquery import cq

# Step 1: Sketch a square with a length and width of 1.5 units on the XY plane as the base of the object.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the square sketch to a height of 0.1125 units to create the three-dimensional base of the object.
result = result.extrude(0.1125)

# Step 3 & 4: Cut a small cylindrical hole with a diameter of 0.15 units at the center of the extruded square.
result = result.faces("+Z").hole(0.15 / 2)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")