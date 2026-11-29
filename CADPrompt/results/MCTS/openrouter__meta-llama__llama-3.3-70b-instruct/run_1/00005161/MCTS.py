from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.38527 units to define the base of the first cylinder.
first_cylinder_base = cq.Workplane("XY").circle(0.38527 / 2)

# Step 2: Extrude the sketched circle to a height of 0.256849 units to create the first cylinder.
first_cylinder = first_cylinder_base.extrude(0.256849)

# Step 3: Sketch a circle with a diameter of 0.256849 units, centered at the base of the first cylinder, to define the base of the second cylinder.
second_cylinder_base = cq.Workplane("XY").circle(0.256849 / 2)

# Step 4: Extrude the second sketched circle to a height of 0.493151 units to create the second cylinder connected to the first one.
second_cylinder = second_cylinder_base.extrude(0.493151)

# Combine the two cylinders
combined_cylinders = first_cylinder.union(second_cylinder)

# Save the output with .val().exportStl("MCTS.stl")
combined_cylinders.val().exportStl("MCTS.stl")