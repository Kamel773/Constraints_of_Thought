from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to create the base of the first cylinder.
result = cq.Workplane("XY").circle(0.75).extrude(0.06)

# Step 3: Sketch a circle with a diameter of 0.75 units, positioned at the center of the first cylinder, to create the base of the second cylinder.
result = result.faces("<Z").workplane().circle(0.375).extrude(0.375)

# Step 4: Sketch a rectangle with a length of 0.21 units and a width of 0.45 units, positioning it on the right side of the second cylinder with a padding of 0.12 units from the edge of the first cylinder to prepare for cutting.
result = result.faces("<Z").workplane().rect(0.21, 0.45).center(0.375 + 0.12 + 0.105, 0).cutThruAll()

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")