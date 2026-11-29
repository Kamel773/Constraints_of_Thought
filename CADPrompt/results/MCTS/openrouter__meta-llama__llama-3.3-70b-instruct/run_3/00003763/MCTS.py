from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.192096 units to create the base of the first cylinder.
first_cylinder = cq.Workplane("XY").circle(0.192096 / 2).extrude(0.248985)

# Step 3: Sketch a circle with a diameter of 0.13302 units, positioned at the center of the first cylinder's base, to create the base of the second cylinder.
second_cylinder = cq.Workplane("XY").circle(0.13302 / 2).extrude(0.220645)

# Step 5: Create a third cylinder with a shorter height of 0.070261 units and a larger diameter of 0.250707 units relative to the first two cylinders.
third_cylinder = cq.Workplane("XY").circle(0.250707 / 2).extrude(0.070261)

# Combine the cylinders
assembly = first_cylinder.union(second_cylinder).union(third_cylinder)

# Step 6: Create a small circular cut-out with a height extending the total length of all three cylinders (0.539891 units) and a diameter of 0.098666 units, centered through the entire assembly.
cut_out = cq.Workplane("XY").circle(0.098666 / 2).extrude(0.539891)

# Subtract the cut-out from the assembly
final_assembly = assembly.cut(cut_out)

# Save the output as an STL file
final_assembly.val().exportStl("MCTS.stl")