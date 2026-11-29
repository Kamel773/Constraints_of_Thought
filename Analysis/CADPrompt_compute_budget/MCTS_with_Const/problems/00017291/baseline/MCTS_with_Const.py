import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

# Create the large cube
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create the 2D triangular profile in XY, with right angle at (0,0)
triangle = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (prism_base, 0),
        (0, prism_height),
        (0, 0)
    ])
    .close()
)

# Extrude the triangle to make the prism
prism = triangle.extrude(prism_length)

# Position the prism so that its bottom edge and left edge align with the cube's min X and min Y edges, and its extrusion runs along the Z axis
# Move the prism so that its base (0,0) sits at the min X, min Y, min Z of the cube
prism = prism.translate((-(cube_size/2), -(cube_size/2), -(cube_size/2)))

# Combine the cube and prism
result = cube.union(prism)

# Export the result as STL
result.val().exportStl("MCTS_with_Const.stl")
