import cadquery as cq

# Cube dimensions
cube_size = 0.747683

# Prism base and height: 1/4th the size of the cube, as specified
prism_base = cube_size / 1.5  # 0.498375
prism_height = prism_base     # Right triangle, base = height
prism_length = cube_size      # Extrude along same direction as cube's length

# Create the large cube
cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

# Create a right triangle in the XY plane at the origin
triangle = (
    cq.Workplane('XY')
    .polyline([
        (0, 0),
        (prism_base, 0),
        (0, prism_height),
        (0, 0)
    ])
    .close()
    .extrude(prism_length)
)

# Position the triangular prism so that its (0,0,0) corner coincides with the (0,0,0) corner of the cube,
# aligning its two shorter edges with the cube's X and Y axes (edges)
# No move needed if both start at (0,0,0)

# Combine both shapes
result = cube.union(triangle)

# Export as STL
result.val().exportStl('CoT.stl')