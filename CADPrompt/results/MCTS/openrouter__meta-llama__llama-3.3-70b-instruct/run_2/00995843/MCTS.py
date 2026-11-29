from cadquery import cq

# Step 1: Create a sketch of a circle with a diameter of 0.567213 units.
result = cq.Workplane("XY").circle(0.567213 / 2).extrude(0.5625)

# Step 2 has been combined with Step 1 as it's a direct extrusion of the circle sketch.

# Step 3: Create a new sketch on the top face of the cylinder and draw a circle with a diameter of 0.266022 units.
result = result.faces(">Z").workplane().circle(0.266022 / 2).extrude(0.1875)

# Step 4 has been combined with Step 3 as it's a direct extrusion of the smaller circle sketch.

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")