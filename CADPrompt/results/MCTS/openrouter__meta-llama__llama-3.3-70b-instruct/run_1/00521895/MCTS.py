from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1 unit and a width of 0.75 units as the base of the rectangular prism.
result = cq.Workplane("XY").rect(1, 0.75)

# Step 2: Extrude the base sketch to a height of 0.75 units to form the rectangular prism.
result = result.extrude(0.75)

# Step 3: Create a hollow cylinder with a diameter of 0.5 units and a height of 0.75 units, positioning it at the center of the rectangular prism.
result = result.faces("+Z").hole(0.25)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")