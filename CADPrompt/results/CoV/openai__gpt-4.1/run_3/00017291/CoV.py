import cadquery as cq

cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

prism = (
    cq.Workplane('YZ')
    .transformed(offset=(-cube_size/2, -cube_size/2, -cube_size/2))
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
    .extrude(prism_length, both=False)  # Removed axis argument
)

result = cube.union(prism)
result.val().exportStl('CoV.stl')