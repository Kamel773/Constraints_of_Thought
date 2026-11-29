import cadquery as cq

# Dimensions
dim_cube = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = dim_cube  # Extrude the prism along the same direction as the cube's length

# Create the large cube
cube = cq.Workplane("XY").box(dim_cube, dim_cube, dim_cube)

# Create the right triangular prism profile
triangle = (
    cq.Workplane("XY")
    .polyline([
        (0, 0),
        (prism_base, 0),
        (0, prism_height),
        (0, 0)
    ])
    .close()
    .extrude(prism_length)
)

# Position the triangular prism so two of its edges align with the cube's edges
# Let's align the triangle's (0,0) with the cube's (minX, minY, minZ), extrude along X (same as cube's length)
# Move triangle to (minX, minY, minZ) of the cube, which is at (-dim_cube/2, -dim_cube/2, -dim_cube/2)
triangle_positioned = triangle.translate((-
    dim_cube/2, -dim_cube/2, -dim_cube/2))

# Combine the shapes into a single object
result = cube.union(triangle_positioned)

# Export as STL
result.val().exportStl("CoT.stl")