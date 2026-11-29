import cadquery as cq
# Create a cylinder with a diameter of 1.5 units and extrude it to a height of 0.06 units.
outer_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.06)
# Create a second cylinder with a diameter of 0.75 units in the middle of the first one, and extrude it to a height of 0.375 units.
inner_cylinder = cq.Workplane("XY").circle(0.375).extrude(0.375)
# Cut off a small rectangle with a length of 0.21 units and a width of 0.45 units from the first cylinder, positioning it on the right side of the second cylinder, ensuring the rectangle is placed with a padding of 0.12 units from the edge of the first cylinder.
rectangle_cutout = cq.Workplane("XY").rect(0.21, 0.45).extrude(-0.06)
result = outer_cylinder - inner_cylinder - rectangle_cutout.translate((0.75 - 0.12 - 0.21 / 2, 0, 0))
result.val().exportStl("MCTS_with_CoT.stl")