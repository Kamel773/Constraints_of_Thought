from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.5 units and a width of 0.5 units on the X-Y plane to serve as the base of the rectangular block.
rect_block = cq.Workplane("XY").rect(0.5, 0.5)

# Step 2: Extrude the sketched rectangle to a height of 0.633333 units to create the rectangular block.
rect_block = rect_block.extrude(0.633333)

# Step 3: Create a cylinder with a height of 0.116667 units and a diameter of 0.316667 units, and position it centered on the top surface of the rectangular block.
cylinder = cq.Workplane("XY").circle(0.316667/2).extrude(0.116667)

# Position the cylinder on top of the rectangular block
combined = rect_block.union(cylinder.translate((0, 0, 0.633333)))

# Step 4: Cut out a cavity from the bottom of the rectangular block, centered with a length of 0.411666 units, a width of 0.411666 units, and a depth of 0.483333 units, considering the 0.05 units recess from the bottom surface.
cavity = cq.Workplane("XY").rect(0.411666, 0.411666).extrude(0.483333)

# Position the cavity at the bottom of the rectangular block
combined = combined.cut(cavity.translate((0, 0, -0.05)))

# Translate the entire model so that the base of the rectangle aligns with the ground plane
result = combined.translate((0, 0, -0.633333 + 0.05 + 0.483333))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")