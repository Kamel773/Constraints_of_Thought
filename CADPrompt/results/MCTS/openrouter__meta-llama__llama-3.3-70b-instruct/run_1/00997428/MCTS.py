from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.503822 units to form the base of the outer cylinder.
outer_cylinder = cq.Workplane("XY").circle(0.503822 / 2).extrude(0.75)

# Step 3: Sketch a smaller circle inside the first one with a diameter of 0.426316 units to form the base of the inner hollow cylinder.
inner_cylinder = cq.Workplane("XY").circle(0.426316 / 2).extrude(-0.710526)

# Combine the outer and inner cylinders to create the hollow cylinder
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Create a horizontal cylindrical rod with a diameter of 0.05921 units and a length of 0.631579 units.
rod = cq.Workplane("XY").circle(0.05921 / 2).extrude(0.631579)

# Position the rod such that it passes through each side of the cylinder, placing it towards the top with a margin of 0.049342 units from the top edge of the cylinder.
result = hollow_cylinder.faces("<Z").workplane().center(0, 0).rect(0.631579, 0.05921, forConstruction=True).vertices().circle(0.05921 / 2).extrude(0.503822)
result = result.cut(rod)
result = result.faces("<Z").workplane().center(0, 0).rect(0.631579, 0.05921, forConstruction=True).vertices().circle(0.05921 / 2).extrude(-0.503822)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")