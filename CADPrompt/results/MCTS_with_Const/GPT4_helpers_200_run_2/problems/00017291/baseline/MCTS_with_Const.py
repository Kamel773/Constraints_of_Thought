import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375  # base and height of right triangle
prism_height = 0.498375
prism_extrude = cube_size

# Create the large cube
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

# Position the prism so two of its edges align with two adjacent edges of the cube
# Place prism at cube's (min X, min Y, min Z); its right-angle corner at cube's min edge
prism = triangle.translate((-
cube_size / 2, -cube_size / 2, -cube_size / 2))

# Combine the cube and the triangular prism
result = cube.union(prism)

# Ensure the overall outer dimensions are still the cube's size (the prism is contained within the cube bounds)

result.val().exportStl("MCTS_with_Const.stl")