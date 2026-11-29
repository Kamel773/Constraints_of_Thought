from cadquery import cq

# Create a sketch of a circle with a radius of 0.75 units to serve as the base of the cylinder.
result = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Create a sketch of a circle with a radius of 0.121621621621622 units to serve as the central circular cutout and position it at the center of the cylinder's base.
cutout = cq.Workplane("XY").circle(0.121621621621622).extrude(0.48649)

# Cut the central circular sketch through the entire height of the cylinder to create the desired cutout.
result = result.cut(cutout)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")