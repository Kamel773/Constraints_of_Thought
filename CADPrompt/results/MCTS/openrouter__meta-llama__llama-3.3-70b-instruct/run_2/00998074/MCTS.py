from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.358436 units
result = cq.Workplane("XY").circle(0.358436 / 2).extrude(0.029536)

# Step 2: Sketch a long thin rectangle with a length of 0.192347 units, a width of 0.592709 units, and a height of approximately 4.15 units
result = result.faces("<Z").workplane().rect(0.192347, 0.592709).extrude(4.15)

# Step 3: Create a small circular hole with a diameter of 0.052367 units near the top edge of the rectangle
result = result.faces(">Z").workplane().center(0, 0.048552).circle(0.052367 / 2).cutThruAll()

# Save the output as an STL file
result.val().exportStl("MCTS.stl")