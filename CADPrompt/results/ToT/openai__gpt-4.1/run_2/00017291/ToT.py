import cadquery as cq

# Cube dimensions
cube_size = 0.747683

# Triangular prism base and height (1/4th the cube size)
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

# Create the cube
cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

# Create the right triangular prism in the XY plane and extrude along Z
prism = (
    cq.Workplane('XY')
      .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
      .close()
      .extrude(prism_length)
)

# Position the prism so that two of its edges align with the cube's edges
# Place the prism at (0, 0, 0) so that its right-angle vertex aligns with the cube's lower left front corner
# (i.e., corner at (-(cube_size/2), -(cube_size/2), -(cube_size/2)))
# Since default cube center is at (0,0,0), and prism starts at (0,0,0), translate prism accordingly
prism = prism.translate((-(cube_size/2), -(cube_size/2), -(cube_size/2)))

# The prism's extrusion is along Z, so it will sit next to the cube
# Combine the two shapes
total = cube.union(prism)

total.val().exportStl('ToT.stl')