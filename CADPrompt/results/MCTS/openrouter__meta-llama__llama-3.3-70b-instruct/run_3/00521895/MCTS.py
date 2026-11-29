from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1 unit and a width of 0.75 units as the base of the rectangular prism.
result = cq.Workplane("XY").rect(1, 0.75)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to form the rectangular prism.
result = result.extrude(0.75)

# Step 3: Create a hollow cylinder with a diameter of 0.5 units and a height of 0.75 units, positioned in the center of the rectangular prism.
result = result.faces("+Z").fillet(0.1)
hole = cq.Workplane("XY").circle(0.25).extrude(0.75)
result = result.cut(hole)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")