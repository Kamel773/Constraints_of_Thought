from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to define the outer boundary of the cylindrical object.
result = cq.Workplane("XY").circle(0.75).extrude(0.09494)

# Step 2: The extrusion is already done in step 1, so we proceed to step 3.
# Step 3: Sketch a circle with a diameter of 0.93038 units, then extrude it through the cylindrical object to create the central hole.
result = result.faces("<Z").workplane().circle(0.46519).extrude(0.09494, combine=False)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")