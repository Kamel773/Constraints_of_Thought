from cadquery import cq

# Step 1: Sketch a square with dimensions of length 0.668421 units and width 0.334211 units.
result = cq.Workplane("XY").rect(0.668421, 0.334211)

# Step 2: Create a circular cutout with a diameter of 0.2625 units positioned at the top-right corner of the square,
# ensuring the circle's quadrant appears as if it has been removed from the corner.
cutout = cq.Workplane("XY").moveTo(0.668421 - 0.2625/2, 0.334211 - 0.2625/2).circle(0.2625/2).extrude(0.668421)

# Step 3: Extrude the sketch with the square and circular cutout to a height of 0.668421 units to form the 3D object.
result = result.extrude(0.668421)

# Step 4: Cut out the circular section from the extruded square.
result = result.cut(cutout)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")