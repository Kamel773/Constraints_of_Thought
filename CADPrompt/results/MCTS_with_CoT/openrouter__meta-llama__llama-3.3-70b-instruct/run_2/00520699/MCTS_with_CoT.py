import cadquery as cq
# Step 1: Sketch a circle with a diameter of 0.15 units to form the base of the thermometer.
thermometer_base = cq.Workplane('XY').circle(0.15 / 2).extrude(0.0375)
# Step 2: Extrude the circle to a height of 0.0375 units to form a small cylinder.
# This step is already included in the previous step.
# Step 3: Add a very long rectangle with dimensions 0.691425 units in length, 0.093715 units in width, and 0.02625 units in height at the top edge of the circle.
thermometer_body = (cq.Workplane('XY')
                    .rect(0.691425, 0.093715)
                    .extrude(0.02625))
# Combine the base and body, and rotate the entire assembly for proper orientation.
result = (cq.Workplane('XY')
          .add(thermometer_base)
          .add(thermometer_body.translate((0, 0, 0.0375)))  # Position the body at the top edge of the base
          .rotate((0, 0, 0), (0, 0, 1), 90))  # Rotate for proper orientation
result.val().exportStl("MCTS_with_CoT.stl")