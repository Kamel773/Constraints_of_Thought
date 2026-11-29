import cadquery as cq

cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375

# Create the cube
cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size, centered=(True, True, True))

# Create the triangle as a closed polyline on 'YZ'
triangle = (
    cq.Workplane('YZ', origin=(cube_size/-2, cube_size/-2, 0))
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
    .extrude(cube_size, both=False)
)

# Union the cube and the triangular prism
result = cube.union(triangle)

# Export the result as STL
result.val().exportStl('CoV.stl')