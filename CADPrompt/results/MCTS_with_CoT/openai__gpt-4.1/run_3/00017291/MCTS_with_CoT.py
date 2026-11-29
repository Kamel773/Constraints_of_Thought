import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

# Step 1: Create the cube at the origin (centered at (0,0,0))
cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

# Step 2: Create the right triangular prism
# The right triangle will be sketched on the XY plane
# Vertices: (0,0), (prism_base,0), (0,prism_height)
triangle = (
    cq.Workplane('XY')
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
    .extrude(prism_length)
)

# Position the prism so that its right-angle corner is aligned with a corner of the cube and its two legs are flush with the cube's adjacent edges
# The cube's minimum corner is at (-cube_size/2, -cube_size/2, -cube_size/2)
# We want the prism's right-angle (0,0,0) at this same point
# Since the prism was created with its base along X, height along Y, and extruded along Z, we need to move it so its origin matches the cube's min corner
prism = triangle.translate((-(cube_size/2), -(cube_size/2), -(cube_size/2)))

# Step 3: Fuse the two solids
result = cube.union(prism)

# Export the final model
result.val().exportStl("MCTS_with_CoT.stl")