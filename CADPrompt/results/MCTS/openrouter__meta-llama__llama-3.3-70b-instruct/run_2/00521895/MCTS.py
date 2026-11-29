from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1 unit and a width of 0.75 units as the base of the rectangular prism.
rect_prism = cq.Workplane("XY").rect(1, 0.75)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to form the rectangular prism.
rect_prism = rect_prism.extrude(0.75)

# Step 3: Create a hollow cylinder with a diameter of 0.5 units and a height of 0.75 units, positioning it at the center of the rectangular prism.
cyl = cq.Workplane("XY").circle(0.25).extrude(0.75)

# Step 4: Cut out the hollow cylinder from the rectangular prism to create the final object with the desired cavity.
result = rect_prism.cut(cyl)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")