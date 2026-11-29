from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.9375 units and a width of 1.5 units to form the base of the object.
result = cq.Workplane("XY").rect(0.9375, 1.5)

# Step 2: Extrude the sketched rectangle to a height of 0.375 units to form the base block of the object.
result = result.extrude(0.375)

# Step 3: Create an L-shaped sketch with one arm having a length of 0.234375 units and a height of 0.328125 units, and the other arm using the length of the base rectangle, then position it on top of the rectangle, aligning it with one of the corners.
L_shape = (cq.Workplane("XY")
              .moveTo(0, 0)
              .lineTo(0.234375, 0)
              .lineTo(0.234375, 0.328125)
              .lineTo(0.9375, 0.328125)
              .close()
              .extrude(0.375)
              )

# Position the L-shaped sketch on top of the rectangle
result = result.union(L_shape.translate((0, 0, 0.375)))

# Ensure the entire structure is centered by translating it vertically by half the height of the base block
result = result.translate((0, 0, -0.1875))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")