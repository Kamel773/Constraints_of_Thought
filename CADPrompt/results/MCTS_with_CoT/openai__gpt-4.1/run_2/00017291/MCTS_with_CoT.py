import cadquery as cq
# Step 1: Create the large cube at the origin
cube_size = 0.747683
cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)
# Step 2: Create the right triangular prism
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size
triangle = (
    cq.Workplane('YZ')
    .moveTo(0, 0)
    .lineTo(prism_base, 0)
    .lineTo(0, prism_height)
    .close()
)
prism = triangle.extrude(prism_length)
# Step 3: Position the prism so its bottom (Y=0) and back (X=0) faces align with the cube's bottom and back faces
prism_aligned = prism.translate((0, 0, 0))
# Combine the shapes
result = cube.union(prism_aligned)
# Export the result
result.val().exportStl("MCTS_with_CoT.stl")