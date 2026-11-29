from cadquery import cq

# Step 1: Sketch a square with a length and width of 1.5 units on the XY plane as the base of the object.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the sketched square to a height of 0.1125 units to create the three-dimensional square base.
result = result.extrude(0.1125)

# Step 3: Create a small hole in the center of the square base by drilling a cylinder with a diameter of 0.15 units through the entire height of the square.
result = result.faces("+Z").hole(0.075)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")