from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.249945 units to serve as the base for the first cylinder.
result = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75)

# Step 2: The extrusion is already handled in Step 1.

# Step 3: Create a second cylinder by extruding a circle with the same diameter of 0.249945 units to a height of 0.75 units, then translate it by 0.125404 units along the Z-axis.
second_cylinder = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75).translate((0, 0, 0.125404))

# Step 4: Subtract the second translated cylinder from the first cylinder to form the crescent shape and then translate the resulting shape by half the width in the negative Y direction to center it.
result = result.cut(second_cylinder).translate((0, -0.75 / 2, 0))

# Export the result to an STL file.
result.val().exportStl("MCTS.stl")