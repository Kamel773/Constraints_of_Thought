from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.38527 units to create the base of the first cylinder.
result = cq.Workplane('XY').circle(0.38527/2).extrude(0.256849)

# Step 3: Sketch a circle with a diameter of 0.256849 units, centered at the base of the first cylinder, to create the base of the second cylinder.
# Since CadQuery doesn't directly support sketching on existing objects, we create the second cylinder separately and then combine.
second_cylinder = cq.Workplane('XY').circle(0.256849/2).extrude(0.493151)

# Combine the two cylinders, ensuring the second is positioned at the base of the first.
combined = result.union(second_cylinder.translate(cq.Vector(0, 0, 0.256849)))

# Save the output as an STL file
combined.val().exportStl("MCTS.stl")