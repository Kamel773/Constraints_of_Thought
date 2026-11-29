from cadquery import cq

# Step 1: Sketch a square in the X-Y plane with dimensions 0.75 units by 0.75 units.
result = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the sketched square along the Z-axis to a height of 0.25 units.
result = result.extrude(0.25)

# Step 3: Sketch another square at the top-right corner of the original square with dimensions 0.15 units by 0.15 units and position it so that their top-right corners touch.
small_square = cq.Workplane("XY").rect(0.15, 0.15).translate((0.75 - 0.15, 0.75 - 0.15, 0.25))

# Step 4: Negatively extrude the smaller square by 0.5 units along the Z-axis to create the missing chunk effect.
result = result.cut(small_square.extrude(-0.5))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")