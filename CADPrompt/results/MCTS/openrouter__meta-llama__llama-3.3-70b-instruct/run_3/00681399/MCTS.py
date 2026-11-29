from cadquery import cq

# Step 1: Sketch a square with dimensions 0.990099 units in length and 0.415842 units in width as the base of the block.
result = cq.Workplane("XY").rect(0.990099, 0.415842)

# Step 2: Extrude the square sketch upwards to a height of 0.990099 units to form the square block.
result = result.extrude(0.990099)

# Step 3: Sketch a circle on the center of the top surface of the block with a diameter of 0.471867 units to create the hole for the hollow pipe.
result = result.faces("+Z").workplane().circle(0.471867 / 2).extrude(-0.990099, combine=False)

# Additional step to sketch an annulus on the same surface where the inner circle matches the diameter of the hole.
result = result.faces("+Z").workplane().circle(0.517113 / 2).circle(0.471867 / 2).extrude(0.334158)

# Translate the entire assembly to be centered and slightly raised by translating it by (0, -0.207921, 0.025308) units.
result = result.translate((0, -0.207921, 0.025308))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")