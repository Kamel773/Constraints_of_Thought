from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.23418 units and a width of 0.617188 units as the base of the lego block.
rect = cq.Workplane("XY").rect(1.23418, 0.617188)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to create the rectangular prism.
prism = rect.extrude(0.75)

# Step 3: Create two short cylinders with a height of 0.140625 units and a diameter of 0.380469 units, positioning them symmetrically at the bottom of the rectangular prism with a specified padding from the edges.
cylinder1 = cq.Workplane("XY").circle(0.380469/2).extrude(0.140625)
# Positioning the first cylinder with the specified padding from the edge
# The padding is 0.118359 units from the edges of the length of the prism
# So, the x-coordinate of the center of the first cylinder will be (1.23418/2 - 0.380469/2 - 0.118359)
cylinder1 = cylinder1.translate((1.23418/2 - 0.380469/2 - 0.118359, 0, 0))

cylinder2 = cq.Workplane("XY").circle(0.380469/2).extrude(0.140625)
# Positioning the second cylinder with the specified padding from the edge
# The x-coordinate of the center of the second cylinder will be (-1.23418/2 + 0.380469/2 + 0.118359)
cylinder2 = cylinder2.translate((-1.23418/2 + 0.380469/2 + 0.118359, 0, 0))

# Step 4: Cut out the volumes of the two cylinders from the bottom of the rectangular prism to create the lego block's connector tubes.
result = prism.cut(cylinder1)
result = result.cut(cylinder2)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")