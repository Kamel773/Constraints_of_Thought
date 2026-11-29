from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units in length and 0.75 units in width as the base shape.
result = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the base sketch to a height of 0.00195 units to create the main rectangular body.
result = result.extrude(0.00195)

# Step 3: Sketch a second rectangle with dimensions 0.281257 units in length and 0.0625 units in width, positioned to the right of the main body, aligned with its vertical midpoint.
result = result.faces("<Z").workplane().moveTo(0.75, 0).rect(0.281257, 0.0625)

# Step 4: Extrude the second sketch to a height of 0.00195 units and position it to connect with the right edge of the main rectangular body, starting halfway up its height.
result = result.extrude(0.00195)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")