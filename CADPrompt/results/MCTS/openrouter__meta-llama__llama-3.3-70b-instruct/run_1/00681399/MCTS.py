from cadquery import cq

# Create a square with dimensions 0.990099 units in length and 0.415842 units in width as the base sketch for the square block.
result = cq.Workplane("XY").rect(0.990099, 0.415842)

# Extrude the square base sketch to a height of 0.990099 units to form the square block.
result = result.extrude(0.990099)

# Sketch a circle on the center of the top surface of the square block with a diameter of 0.471867 units to create the circular hole.
hole = cq.Workplane("XY").circle(0.471867 / 2).extrude(-0.990099)

# Perform a negative extrusion of the circular hole sketch to create the hollow interior of the square block.
result = result.cut(hole)

# Sketch an annulus on the same surface where the inner circle matches the diameter of the hole.
annulus = cq.Workplane("XY").circle(0.517113 / 2).extrude(0.334158) - cq.Workplane("XY").circle(0.471867 / 2).extrude(0.334158)

# Extrude this annulus upwards by 0.334158 units, almost matching the height of the square block, to form the hollow pipe.
result = result.union(annulus)

# Adjust the entire assembly to be centered and slightly raised by translating it by (0, -0.207921, 0.025308) units.
result = result.translate((0, -0.207921, 0.025308))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")