import cadquery as cq

cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_extrude = cube_size

cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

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

# Position the prism so its right triangle corner at (0,0,0) aligns with cube's min X, min Y, min Z
# Since both shapes are centered at (0,0,0), cube goes from (-cube_size/2,-cube_size/2,-cube_size/2) upwards
# Move the prism so its XY corner at (0,0) is at (-cube_size/2, -cube_size/2) and it extrudes along Z
prism = triangle.translate((-cube_size/2, -cube_size/2, -cube_size/2))

result = cube.union(prism)

result.val().exportStl("MCTS_with_Const.stl")
