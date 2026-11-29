from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.249945 units to define the base of the first cylinder.
result = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75)

# Step 2: The extrusion is already done in step 1.

# Step 3: Sketch a second circle with the same diameter of 0.249945 units and extrude it to a height of 0.75 units, then translate the resulting cylinder by 0.125404 units along the Z-axis to create the second cylinder for subtraction.
second_cylinder = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75).translate((0, 0, 0.125404))

# Step 4: Subtract the second translated cylinder from the first cylinder and then translate the resulting crescent shape by half the width in the negative Y direction to center it.
result = result.cut(second_cylinder).translate((0, -0.75 / 2, 0))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")