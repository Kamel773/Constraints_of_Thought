from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units by 0.52105 units to serve as the base of the rectangular prism.
rectangular_prism = cq.Workplane("XY").rect(1.5, 0.52105)

# Step 2: Extrude the base sketch to a height of 0.15789 units to form the rectangular prism.
rectangular_prism = rectangular_prism.extrude(0.15789)

# Step 3: Cut out a semi-circle shape from the length of the rectangular prism with a diameter of 1.701232 units, positioned at the center of one of the longer faces and extruded through the height of the prism.
semi_circle_cutout = cq.Workplane("XY").moveTo(0.75 - 0.5 * 1.701232, 0).circle(1.701232 / 2).extrude(0.15789)

# Step 4: Position the semi-circle cutout to align with the center of one of the longer faces of the rectangular prism, ensuring it is symmetrically located along the length of the prism.
result = rectangular_prism.cut(semi_circle_cutout)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")