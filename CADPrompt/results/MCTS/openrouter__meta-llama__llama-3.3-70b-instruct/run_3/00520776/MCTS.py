from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to form the outer boundary of the cylinder.
outer_circle = cq.Workplane("XY").circle(0.75).extrude(0.381001)

# Step 2 & 3: Extrude the outer circle sketch positively to a height of 0.381001 units to form the cylinder and sketch a circle with a diameter of 0.060198 units centered within the outer circle to define the vertical hole.
cylinder = outer_circle
hole_circle = cq.Workplane("XY").circle(0.030099)

# Step 4: Negatively extrude the smaller circle sketch through the entire height of the cylinder to create the vertical hole.
cylinder_with_hole = cylinder.cut(hole_circle.extrude(0.381001))

# Save the output with .val().exportStl("MCTS.stl")
cylinder_with_hole.val().exportStl("MCTS.stl")