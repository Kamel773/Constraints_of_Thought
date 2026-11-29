from cadquery import cq

# Step 1: Sketch a square in the X-Y plane with dimensions 0.75 units by 0.75 units
result = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the base square sketch along the Z-axis to a height of 0.25 units
result = result.extrude(0.25)

# Step 3: Sketch another square at the top-right corner of the original square with dimensions 0.15 units by 0.15 units
small_square = (cq.Workplane("XY")
                  .transformed(offset=(0.75-0.15, 0.75-0.15, 0.25))
                  .rect(0.15, 0.15))

# Step 4: Negatively extrude the smaller square sketch by 0.5 units
result = result.cut(small_square.extrude(-0.5))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")