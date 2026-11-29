import cadquery as cq

cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

triangle = (
    cq.Workplane("YZ")
    .polyline([
        (0, 0),
        (prism_base, 0),
        (0, prism_height),
        (0, 0)
    ])
    .close()
    .extrude(prism_length)
)

# The triangle's (0,0,0) is at the origin. Its extrusion is along X, so its extent in X is [0, cube_size].
# Place it so that its (0,0,0) aligns with the cube's (-cube_size/2, -cube_size/2, -cube_size/2)
prism = triangle.translate((-cube_size/2, -cube_size/2, -cube_size/2))

result = cube.union(prism)

result.val().exportStl("MCTS_with_Const.stl")
