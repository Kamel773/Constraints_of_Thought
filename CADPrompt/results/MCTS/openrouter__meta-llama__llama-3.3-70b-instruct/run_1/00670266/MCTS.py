from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.08869 units in length and 0.870954 units in width.
result = cq.Workplane("XY").rect(1.08869, 0.870954)

# Step 2: Extrude the rectangle sketch to a height of 0.108869 units.
result = result.extrude(0.108869)

# Step 3: Round the top edges of the rectangle with a fillet of 0.217746 units.
result = result.edges("<Z").fillet(0.01) # the fillet value should be less than the edge length

# Additional step: Centered just below the top edges, incorporate a small circular cutout with a diameter of 0.195965 units, positioned at an offset of 0.228625 units from the left edge.
result = result.faces("<Z").workplane().hole(0.195965/2, 0.228625, 0)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")