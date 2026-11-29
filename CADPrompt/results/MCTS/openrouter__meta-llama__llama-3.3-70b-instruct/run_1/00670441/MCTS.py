from cadquery import cq

# Step 1: Sketch a regular octagon with each side measuring 1.00328 units on the XY plane.
result = cq.Workplane("XY").polygon(8, 1.00328)

# Step 2: Extrude the octagon sketch to a height of 0.271665 units.
result = result.extrude(0.271665)

# Step 3: Rotate the extruded octagon 22.4 degrees around the Z-axis and then -90 degrees around the X-axis.
result = result.rotate((0, 0, 1), (0, 0, 0), 22.4).rotate((1, 0, 0), (0, 0, 0), -90)

# Translate the object to the position (-0.176576, 0, 0.286546)
result = result.translate((-.176576, 0, .286546))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")