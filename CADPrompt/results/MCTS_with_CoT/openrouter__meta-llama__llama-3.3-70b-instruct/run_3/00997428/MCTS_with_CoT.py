import cadquery as cq
# Step 1: Sketch a circle with a diameter of 0.503822 units as the base of the outer cylinder.
outer_cylinder = cq.Workplane("XY").circle(0.503822 / 2).extrude(0.75)
# Step 2: Extrude the base sketch of the outer cylinder vertically to a height of 0.75 units.
# This step is already covered in the previous line.
# Step 3: Sketch a smaller circle inside the first one with a diameter of 0.426316 units as the base of the inner cylinder.
inner_cylinder = cq.Workplane("XY").circle(0.426316 / 2).extrude(-0.710526)
# Step 4: Extrude the inner cylinder's base sketch negatively downwards by 0.710526 units to create the hollow space inside the outer cylinder.
# This step is already covered in the previous line.
# Create a horizontal cylindrical rod with a diameter of 0.05921 units and a length of 0.631579 units.
horizontal_rod = cq.Workplane("XY").circle(0.05921 / 2).extrude(0.631579)
# Position this rod such that it passes through each side of the cylinder, placing it towards the top with a margin of 0.049342 units from the top edge of the cylinder.
horizontal_rod = horizontal_rod.translate((0, 0, 0.75 - 0.049342))
# Combine all the parts to form the final object.
result = outer_cylinder.cut(inner_cylinder).union(horizontal_rod)
result.val().exportStl("MCTS_with_CoT.stl")