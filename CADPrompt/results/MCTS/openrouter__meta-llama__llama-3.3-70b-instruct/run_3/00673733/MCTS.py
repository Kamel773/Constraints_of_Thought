from cadquery import cq

# Create a cylinder with a width of 0.75 units and a diameter of 0.249945 units.
result = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75)

# Create a second cylinder with the same dimensions as the first, but translated by 0.125404 units along the Z-axis.
cylinder2 = cq.Workplane("XY").circle(0.249945 / 2).extrude(0.75).translate((0, 0, 0.125404))

# Subtract the second cylinder from the first to form a crescent shape.
result = result.cut(cylinder2)

# Translate the resulting shape by half the width in the negative Y direction to center it.
result = result.translate((0, -0.75 / 2, 0))

# Save the output as an STL file.
result.val().exportStl("MCTS.stl")