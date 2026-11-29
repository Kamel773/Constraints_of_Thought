from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.15 units to form the base of the thermometer.
thermometer_base = cq.Workplane("XY").circle(0.15 / 2).extrude(0.0375)

# Step 2: Extrude the circle to a height of 0.0375 units to form the small cylinder that will serve as the thermometer's base.
# This step is already included in the previous step.

# Step 3: Sketch a rectangle with dimensions 0.691425 units in length, 0.093715 units in width, and position it at the top edge of the circle to form the thermometer's elongated body.
thermometer_body = cq.Workplane("XY").rect(0.691425, 0.093715).extrude(0.02625)

# Position the thermometer body at the top edge of the thermometer base.
thermometer_body = thermometer_body.translate((0, 0, 0.0375))

# Combine the thermometer base and body.
thermometer = thermometer_base.union(thermometer_body)

# Rotate the entire assembly for proper orientation.
thermometer = thermometer.rotate((0, 0, 0), (0, 1, 0), 90)

# Save the output as an STL file.
thermometer.val().exportStl("MCTS.stl")