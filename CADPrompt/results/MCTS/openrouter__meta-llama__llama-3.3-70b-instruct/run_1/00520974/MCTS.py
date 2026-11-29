from cadquery import cq

# Step 1: Sketch a square with sides of 0.25 units on the X-Y plane as the base shape.
result = cq.Workplane('XY').rect(0.25, 0.25)

# Step 2: Extrude the sketched square to a length of 0.5 units along the Z-axis.
result = result.extrude(0.5)

# Step 3: The positioning is not necessary in this case as we are creating the object at the origin.
# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")