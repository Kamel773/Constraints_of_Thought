from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to define the outer boundary of the cylinder.
outer_circle = cq.Workplane("XY").circle(0.75).extrude(0.381001)

# Step 2: Extrude the outer circle sketch positively to a height of 0.381001 units to form the cylinder.
# This step is already included in the previous step.

# Step 3: Sketch a circle with a diameter of 0.060198 units centered within the outer circle to define the hole.
inner_circle = cq.Workplane("XY").circle(0.030099)

# Step 4: Negatively extrude the smaller circle sketch through the entire height of the cylinder to create the vertical hole.
cylinder_with_hole = outer_circle.faces("+Z").workplane().hole(0.030099, 0.381001)

# Save the output with .val().exportStl("MCTS.stl")
cylinder_with_hole.val().exportStl("MCTS.stl")