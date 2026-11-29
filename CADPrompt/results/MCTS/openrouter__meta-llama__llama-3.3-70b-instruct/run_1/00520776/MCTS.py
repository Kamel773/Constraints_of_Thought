from cadquery import cq

cq = cq

# Step 1: Sketch a circle with a diameter of 1.5 units to define the outer boundary of the cylinder.
result = cq.Workplane('XY').circle(1.5 / 2).extrude(0.381001)

# Step 3: Sketch a circle with a diameter of 0.060198 units centered within the outer circle to define the hole through the cylinder.
hole = cq.Workplane('XY').circle(0.060198 / 2).extrude(-0.381001)

# Step 4: Extrude the smaller circle sketch negatively through the entire height of the cylinder to create the hole.
result = result.cut(hole)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")