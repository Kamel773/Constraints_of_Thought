import cadquery as cq

# Cube dimensions
cube_size = 0.747683

# Triangular prism dimensions
tri_base = 0.498375
tri_height = 0.498375
prism_length = cube_size

# Step 1: Create the cube at the origin
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Step 2: Create a right triangle profile on XY plane at origin
triangle = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (tri_base, 0),
        (0, tri_height),
        (0, 0)
    ])
    .close()
)
# Extrude the triangle to make the prism
prism = triangle.extrude(prism_length)

# Step 3: Position the prism so its right-angle vertex at (0,0,0) will coincide with the cube's (-cube_size/2, -cube_size/2, -cube_size/2)
# The prism's two legs are along +X and +Y from its local origin, which should align with the cube's edges from this corner
prism = prism.translate(( -cube_size/2, -cube_size/2, -cube_size/2 ))

# Combine the solids
result = cube.union(prism)

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")