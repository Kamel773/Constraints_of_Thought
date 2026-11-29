from cadquery import cq

cq = cq

# Step 1: Sketch a circle with a diameter of 0.192096 units to create the base of the first cylinder.
first_cylinder_base = cq.Workplane("XY").circle(0.192096 / 2).extrude(0.248985)

# Step 2: Extrude the sketched circle to a height of 0.248985 units to create the first cylinder.
first_cylinder = first_cylinder_base

# Step 3: Create a second cylinder by sketching a circle with a diameter of 0.13302 units, then extrude it to a height of 0.220645 units, positioning its base at the center of the first cylinder's base.
second_cylinder = (cq.Workplane("XY").circle(0.13302 / 2).extrude(0.220645))

# Step 4: Create a third cylinder by sketching a circle with a diameter of 0.250707 units, then extrude it to a height of 0.070261 units, positioning its base at the center of the second cylinder's other base.
third_cylinder = (cq.Workplane("XY").circle(0.250707 / 2).extrude(0.070261))

# Combine the cylinders
combined_cylinders = first_cylinder.union(second_cylinder).union(third_cylinder)

# Create a small circular cut-out with a height extending the total length of all three cylinders (0.539891 units) and a diameter of 0.098666 units, centered through the entire assembly.
cut_out = cq.Workplane("XY").circle(0.098666 / 2).extrude(0.539891)

# Subtract the cut-out from the combined cylinders
result = combined_cylinders.cut(cut_out)

# Save the output
result.val().exportStl("MCTS.stl")