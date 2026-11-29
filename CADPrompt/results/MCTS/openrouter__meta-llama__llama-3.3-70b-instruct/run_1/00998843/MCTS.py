from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.5 units in length and 0.75 units in width and extrude it to form the base
base = cq.Workplane("XY").rect(0.5, 0.75).extrude(0.15)

# Step 2: Sketch another rectangle on top of the first, positioned at one end, with dimensions 0.5 units in length and 0.35 units in width and extrude it to form the upper block
upper = cq.Workplane("XY").rect(0.5, 0.35).translate((0, 0.2, 0)).extrude(0.15).translate((0, 0, 0.15))

# Combine the base and upper blocks
tiered_object = base.union(upper)

# Create a circular hole with a diameter of 0.2 units through the center of the upper block
tiered_object = tiered_object.cut(cq.Workplane("XY").circle(0.1).extrude(-0.3).translate((0, 0.2, 0.3)))

tiered_object = tiered_object.translate((0, -0.2, -0.075))  # Adjust the position to align with the origin
tiered_object.val().exportStl("MCTS.stl")