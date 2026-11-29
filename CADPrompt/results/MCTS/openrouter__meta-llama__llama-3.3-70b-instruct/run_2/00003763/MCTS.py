from cadquery import cq

cq = cq

# Step 1: Sketch a circle with a diameter of 0.192096 units to create the base of the first cylinder.
result = cq.Workplane("XY").circle(0.192096 / 2).extrude(0.248985)

# Step 2: The first cylinder is created in step 1.

# Step 3: Create a second cylinder by sketching a circle with a diameter of 0.13302 units, then extrude it to a height of 0.220645 units, and position it at the center of the first cylinder's base.
result = result.union(cq.Workplane("XY").circle(0.13302 / 2).extrude(0.220645))

# Step 4: Create a third cylinder by sketching a circle with a diameter of 0.250707 units, then extrude it to a height of 0.070261 units, and position it at the center of the second cylinder's other base.
result = result.union(cq.Workplane("XY").circle(0.250707 / 2).extrude(0.070261).translate((0, 0, 0.248985 + 0.220645)))

# Create a small circular cut-out with a height extending the total length of all three cylinders (0.539891 units) and a diameter of 0.098666 units, centered through the entire assembly.
result = result.cut(cq.Workplane("XY").circle(0.098666 / 2).extrude(0.539891))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")