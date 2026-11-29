import cadquery as cq
# Step 1: Sketch a circle with a diameter of 0.503822 units as the base of the outer cylinder.
outer_cylinder = cq.Workplane("XY").circle(0.503822 / 2).extrude(0.75)
# Step 3: Sketch a smaller circle inside the first one with a diameter of 0.426316 units to define the inner boundary of the hollow space.
hollow_space = cq.Workplane("XY").circle(0.426316 / 2).extrude(-0.710526)
# Combine the outer cylinder and the hollow space
bucket = outer_cylinder.cut(hollow_space)
# Step: Create a horizontal cylindrical rod with a diameter of 0.05921 units and a length of 0.631579 units.
rod = cq.Workplane("XY").circle(0.05921 / 2).extrude(0.631579)
# Position the rod towards the top with a margin of 0.049342 units from the top edge of the cylinder.
rod = rod.translate((0, -0.503822/2 - 0.05921/2, 0.75 - 0.049342))
# Combine the bucket and the rod
result = bucket.union(rod)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")