from cadquery import cq

# Step 1: Sketch a circle with a radius of 0.75 units to define the outer boundary of the cylinder's base.
result = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Step 3: Sketch a circle with a radius of 0.121621621621622 units to define the central circular cutout and position it at the center of the cylinder's base.
cutout = cq.Workplane("XY").circle(0.121621621621622).extrude(0.48649)

# Step 4: Cut the central circular sketch through the entire height of the cylinder to create the cutout.
result = result.cut(cutout)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")