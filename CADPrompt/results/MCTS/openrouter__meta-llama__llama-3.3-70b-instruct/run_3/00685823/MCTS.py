from cadquery import cq

# Step 1: Sketch a square with dimensions of length 0.668421 units and width 0.334211 units as the base shape.
result = cq.Workplane("XY").rect(0.668421, 0.334211).extrude(0.668421)

# Step 2: Create a circular cutout with a diameter of 0.2625 units positioned at the top-right corner of the square,
# ensuring the circle's quadrant appears as if it has been removed from the corner.
result = result.cut(cq.Workplane("XY").moveTo(0.668421 - 0.2625/2, 0.334211 - 0.2625/2).circle(0.2625/2).extrude(0.668421))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")