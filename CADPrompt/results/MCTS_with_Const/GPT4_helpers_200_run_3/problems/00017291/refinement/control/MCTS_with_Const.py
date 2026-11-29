import cadquery as cq

# Cube dimensions
cube_size = 0.747683
# Prism base and height
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

# Create the cube centered at origin
cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

# Create a right triangle profile in the XY plane at origin (right angle at (0,0))
triangle = (
    cq.Workplane('XY')
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
    .extrude(prism_length)
)

# The cube is centered at the origin. Its min corner is (-cube_size/2, -cube_size/2, -cube_size/2).
# The prism's right-angle vertex is at (0,0,0), with its base along +X and height along +Y.
# To align the prism so its right-angle vertex coincides with the cube's min corner, translate:
prism = triangle.translate((-(cube_size/2), -(cube_size/2), -(cube_size/2)))

# The prism is now touching and aligned with the cube such that two of its edges coincide with two cube edges.
# Combine the two solids (the request only says they must touch, not be fused, but union keeps them as one solid)
result = cube.union(prism)

result.val().exportStl("MCTS_with_Const.stl")
