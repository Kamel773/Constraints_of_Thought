from cadquery import cq

# Step 1: Sketch a 0.75 by 0.75 units square in the X-Y plane as the base of the object.
base_square = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the base square sketch along the Z-axis to a height of 0.25 units.
base_extrude = base_square.extrude(0.25)

# Step 3: Sketch a 0.15 by 0.15 units square at the top-right corner of the original square, ensuring their top-right corners touch, to define the area where the chunk will be removed.
chunk_square = cq.Workplane("XY").rect(0.15, 0.15).translate((0.75 - 0.15, 0.75 - 0.15, 0))

# Step 4: Negatively extrude the smaller square sketch by 0.5 units to create the missing chunk effect in the original object.
result = base_extrude.cut(chunk_square.extrude(-0.5))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")