import cadquery as cq

# Cube dimensions
cube_size = 0.747683

# Triangular prism dimensions (1/4th the size of cube)
prism_base = 0.498375  # base of right triangle
prism_height = 0.498375  # height of right triangle
prism_length = cube_size  # extrusion along Z

# 1. Create the cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size, centered=(True, True, True))

# 2. Create the triangular prism
# The triangle's right angle is at (0,0), base along X, height along Y.
triangle = [
    (0, 0),
    (prism_base, 0),  # base
    (0, prism_height),  # height
    (0, 0)  # close the triangle
]
prism = (
    cq.Workplane("XY")
    .polyline(triangle)
    .close()
    .extrude(prism_length)
)

# 3. Position the prism so that two edges align with the cube's minimum X and Y edges, and flush at the bottom (min Z)
# The cube is centered at (0,0,0), so its min X, Y, Z are all at -cube_size/2
prism = (
    prism.translate((
        -cube_size / 2,       # shift so prism's (0,0) aligns with cube's min X
        -cube_size / 2,       # shift so prism's (0,0) aligns with cube's min Y
        -cube_size / 2        # shift so prism's base is at cube's min Z
    ))
)

# 4. Combine the two shapes
total = cube.union(prism)

# 5. Export to STL
total.val().exportStl("CoT_RS.stl")
