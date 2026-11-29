from cadquery import cq

# Step 1: Sketch a right triangle in the ZX plane with a base of 0.75 units and a height of 0.75 units.
triangle = cq.Workplane("ZX").moveTo(0, 0).lineTo(0.75, 0).lineTo(0, 0.75).close()

# Step 2: Extrude the triangular sketch to a thickness of 0.03 units along the Y-axis to form the prism.
prism = triangle.extrude(0.03)

# Step 3: Translate the resulting prism along the Y-axis to center it.
result = prism.translate((0, -0.015, 0))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")