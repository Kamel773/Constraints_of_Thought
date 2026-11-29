from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.00875 units, a width of 0.74801 units, and a height of 0.03125 units to form the base object.
result = cq.Workplane("XY").rect(0.74801, 0.00875).extrude(0.03125)

# Step 2: Extrude the sketch to a height of 0.03125 units to form the base object. (Already done in step 1)

# Step 3: Create a small rectangular cutout with a width of 0.1625 units and a height of 0.0125 units, positioned 0.01875 units from the left edge and approximately 1/4th the length from the bottom right side of the original rectangle.
cutout = cq.Workplane("XY").rect(0.1625, 0.0125).translate((0.01875, 0.00875/4 - 0.0125/2, 0))

# Step 4: Cut the small rectangular cutout from the base object using the created cutout shape, ensuring correct positioning and dimensions.
result = result.cut(cutout.extrude(0.03125))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")