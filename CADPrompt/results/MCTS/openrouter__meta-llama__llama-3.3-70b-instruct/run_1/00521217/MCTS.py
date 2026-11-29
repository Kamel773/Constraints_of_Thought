from cadquery import cq

# Step 1: Sketch a circle with a diameter of 0.059646 units to create the base of the large cylinder.
result = cq.Workplane("XY").circle(0.059646 / 2).extrude(0.750036)

# Step 3: Sketch a circle with a diameter of 0.029823 units, centered at the bottom of the large cylinder, to create the base of the smaller cylinder.
smaller_cylinder = cq.Workplane("XY").circle(0.029823 / 2).extrude(3.75018)

# Combine the two cylinders
combined = result.union(smaller_cylinder.translate((0, 0, -3.75018)))

# Save the output as an STL file
combined.val().exportStl("MCTS.stl")