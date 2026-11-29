import cadquery as cq
# Step 1: Sketch a circle with a diameter of 0.15 units to form the base of the thermometer.
thermometer_base = cq.Workplane("XY").circle(0.15 / 2).extrude(0.0375)
# Step 2: Extrude the circle to a height of 0.0375 units to form a small cylinder.
# Already done in the previous step.
# Step 3: Add a very long rectangle with dimensions 0.691425 units in length, 0.093715 units in width, and 0.02625 units in height at the top edge of the circle.
thermometer_scale = (
    cq.Workplane("XY")
   .rect(0.691425, 0.093715)
   .extrude(0.02625)
   .translate((0, 0, 0.0375 - 0.02625 / 2))
)
# Combine the cylinder and the rectangle.
result = thermometer_base.union(thermometer_scale)
# Rotate the entire assembly for proper orientation.
result = result.rotate((0, 0, 0), (0, 0, 1), 90)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")