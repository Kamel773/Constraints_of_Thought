from cadquery import cq

# Create a sketch of a circle with a diameter of 0.988192 units to form the base of the cylinder.
result = cq.Workplane("XY").circle(0.988192 / 2).extrude(0.75)

# Create a sketch of a regular octagon with a diameter of 0.79436 units on the top face of the cylindrical object,
# ensuring it is centered and aligned with the cylinder's axis.
octagon = cq.Workplane("XY").polygon(8, 0.79436 / 2)

# Negatively extrude the octagonal sketch through the entire height of the cylinder to create the octagonal hole.
result = result.cut(octagon.extrude(-0.75))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")