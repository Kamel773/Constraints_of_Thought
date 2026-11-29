from cadquery import cq

# Create a cylinder with a height of 0.09494 units and an outer diameter of 1.5 units.
result = cq.Workplane("XY").circle(0.75).extrude(0.09494)

# Create a central hole through the cylinder with a diameter of 0.93038 units and the same height as the cylinder.
hole = cq.Workplane("XY").circle(0.46519).extrude(0.09494)

# Position the hole at the center of the cylinder to create the desired central cavity.
# This step is implicitly handled by CadQuery as we are working on the same workplane

# Extrude the hole sketch through the cylinder to create the central cavity.
result = result.cut(hole)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")