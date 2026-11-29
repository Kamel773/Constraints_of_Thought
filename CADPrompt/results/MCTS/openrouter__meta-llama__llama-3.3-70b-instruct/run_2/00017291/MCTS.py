from cadquery import cq

# Step 1: Sketch the base of the large cube with dimensions 0.747683 units for length and width.
result = cq.Workplane("XY").rect(0.747683, 0.747683)

# Step 2: Extrude the sketched cube base to a height of 0.747683 units to create the large cube.
cube = result.extrude(0.747683)

# Step 3: Sketch the base of the right triangular prism with a base length and height of 0.498375 units,
# then position it adjacent to the cube, aligning two of its edges with the edges of the cube.
triangle = cq.Workplane("XY").moveTo(0.747683 - 0.498375, 0).lineTo(0.747683, 0).lineTo(0.747683 - 0.498375, 0.498375).close()

# Step 4: Extrude the sketched triangular prism base to a length of 0.747683 units to create the right triangular prism and complete the object.
prism = triangle.extrude(0.747683)

# Combine the cube and the triangular prism into a single object
obj = cube.union(prism)

# Save the output with .val().exportStl("MCTS.stl")
obj.val().exportStl("MCTS.stl")