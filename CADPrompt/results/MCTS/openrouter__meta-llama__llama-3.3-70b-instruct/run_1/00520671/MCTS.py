from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to create the base of the first cylinder.
result = cq.Workplane("XY").circle(0.75).extrude(0.06)

# Step 2: The first cylinder is already created in step 1.

# Step 3: Sketch a circle with a diameter of 0.75 units to create the base of the second cylinder, and position it at the center of the first cylinder.
second_cylinder = cq.Workplane("XY").circle(0.375).extrude(0.375)

# Step 4: Extrude the second cylinder's base sketch to a height of 0.375 units and then sketch a rectangle with a length of 0.21 units and a width of 0.45 units, positioned on the right side of the second cylinder with a padding of 0.12 units from the edge of the first cylinder, in preparation for cutting it out from the first cylinder.
rectangle = cq.Workplane("XY").rect(0.21, 0.45).extrude(-0.06)
rectangle = rectangle.translate((0.75 - 0.12 - 0.21/2, 0, 0))
result = result.cut(rectangle)
result = result.union(second_cylinder)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")