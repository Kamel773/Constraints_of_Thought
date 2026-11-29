import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375  # base and height of right triangle
prism_height = 0.498375
prism_extrude = cube_size

# Create the large cube centered at the origin
cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

# Create the right triangular prism in the XY plane, extruded along Z
triangle = (
    cq.Workplane('XY')
    .polyline([
        (0, 0),
        (prism_base, 0),
        (0, prism_height),
        (0, 0)
    ])
    .close()
    .extrude(prism_extrude)
)

# Position the prism so its right-angle corner aligns with the cube's (-X, -Y, -Z) corner
# The prism is contained within the cube, touching two of its edges (at min X and min Y)
# Cube extends from (-cube_size/2, -cube_size/2, -cube_size/2) to (cube_size/2, cube_size/2, cube_size/2)
# Prism base is along X, height along Y, extruded along Z
prism = triangle.translate((-
    cube_size / 2, -cube_size / 2, -cube_size / 2))

# Combine the cube and the triangular prism
result = cube.union(prism)

result.val().exportStl("MCTS_with_Const.stl")
