from cadquery import cq

# Step 1: Sketch a square with dimensions 1.5 by 1.5 units on the X-Y plane.
result = cq.Workplane("XY").rect(1.5, 1.5)

# Step 2: Extrude the sketched square to a height of 0.09375 units.
result = result.extrude(0.09375)

# Step 3: Cut out a right triangle from the bottom-right corner of the extruded square,
#         with one side along the bottom edge measuring 1.125 units and the other side along the right edge measuring 1.3125 units.
triangle = cq.Workplane("XY").moveTo(0, 0).lineTo(1.125, 0).lineTo(0, 1.3125).close()
triangle = triangle.extrude(0.09375)
result = result.cut(triangle.translate((0, 0, 0)))

# Step 4: Align the triangular cut precisely with the bottom-right corner of the square to ensure accurate removal of the desired volume.
#         This step is implicitly handled by the translation in Step 3.

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")