from cadquery import cq

# Step 1: Sketch a circle with a diameter of 1.5 units to serve as the base of the larger cylinder.
result = cq.Workplane("XY").circle(0.75).extrude(0.114796)

# Step 3: Sketch a circle with a diameter of 1.17857 units to serve as the base of the smaller cylinder.
smaller_cylinder = cq.Workplane("XY").circle(0.589285).extrude(0.306123)

# Position the smaller cylinder on top of the larger one by translating it vertically by the height of the base cylinder.
result = result.union(smaller_cylinder.translate((0, 0, 0.114796)))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")