from cadquery import cq

# Step 1: Sketch a square with dimensions 0.990099 units in length and 0.415842 units in width as the base of the block.
result = cq.Workplane("XY").rect(0.990099, 0.415842)

# Step 2: Extrude the sketched square upwards to a height of 0.990099 units to form the square block.
result = result.extrude(0.990099)

# Step 3: Sketch a circle with a diameter of 0.471867 units on the center of the top surface of the block, and then perform a negative extrusion to create a circular hole.
result = result.faces("+Z").workplane().circle(0.471867/2).cutThruAll()

# Step 4: Sketch an annulus on the top surface of the block with an inner circle matching the diameter of the hole and an outer circle with a diameter of 0.517113 units.
result = result.faces("+Z").workplane().circle(0.517113/2).circle(0.471867/2).extrude(0.334158)

# Translate the entire assembly to be centered and slightly raised by translating it by (0, -0.207921, 0.025308) units.
result = result.translate((0, -0.207921, 0.025308))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")