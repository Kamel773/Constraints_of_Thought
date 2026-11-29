from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.15 units as the base of the thermometer.
result = cq.Workplane('XY').circle(0.15 / 2).extrude(0.0375)

# Step 2: Extrude the circle to a height of 0.0375 units to form a small cylinder.
# This step is already included in the previous step.

# Step 3: Create a rectangle with dimensions 0.691425 units in length, 0.093715 units in width, and position it at the top edge of the cylinder, then extrude it to a height of 0.02625 units.
result = result.faces('>Z').workplane().rect(0.691425, 0.093715).extrude(-0.02625)

# Rotate the entire assembly for proper orientation.
result = result.rotate((0, 0, 0), (0, 1, 0), 90)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")