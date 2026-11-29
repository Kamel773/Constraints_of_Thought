import cadquery as cq

# Step 1: Create the large cube at the origin
cube_size = 0.747683
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Step 2: Create the right triangular prism
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
    .extrude(prism_length)
)

# Step 3: Position the prism so its right-angle vertex coincides with one corner of the cube and its legs align with two cube edges
# Place the right-angle vertex of the triangle at the cube's (-cube_size/2, -cube_size/2, -cube_size/2) corner
# The triangle base aligns along X, height along Y, and extrusion along Z
prism_aligned = triangle.translate((
    -cube_size/2,    # X: align base start to cube min X
    -cube_size/2,    # Y: align height start to cube min Y
    -cube_size/2     # Z: extrusion along Z, align start to cube min Z
))

# Combine the cube and prism
result = cube.union(prism_aligned)

# Export the result
result.val().exportStl("MCTS_with_CoT.stl")