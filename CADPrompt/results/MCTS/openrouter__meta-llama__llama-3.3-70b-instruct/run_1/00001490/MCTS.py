from cadquery import cq

cq = cq

# Create a sketch of a circle with a radius of 0.75 units to serve as the base of the cylinder.
result = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Create a second sketch of a circle with a radius of 0.121621621621622 units to define the central circular cutout.
result = result - cq.Workplane("XY").circle(0.121621621621622).extrude(0.48649)

# The resulting cylinder is already positioned in the desired location and orientation within the CAD model space.
result = result.val().exportStl("MCTS.stl")