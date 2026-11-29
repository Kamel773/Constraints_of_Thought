import cadquery as cq

cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

# Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the triangular prism profile in the YZ plane (base along Y, height along Z)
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

# Position the prism so that two of its edges align with two edges of the cube
# Place the prism so its (0,0,0) corner coincides with the cube's (-cube_size/2, -cube_size/2, -cube_size/2)
prism = triangle.translate(( -cube_size/2, -cube_size/2, -cube_size/2 ))

# Fuse the cube and the prism
result = cube.union(prism)

result.val().exportStl("MCTS_with_Const.stl")