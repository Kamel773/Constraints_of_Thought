import cadquery as cq

# Cube dimensions
cube_size = 0.747683
# Prism base and height
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

# Create the cube
cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

# Create a right triangle profile in XY plane at (0,0)
triangle = (
    cq.Workplane('XY')
    .polyline([(0, 0), (prism_base, 0), (0, prism_height), (0, 0)])
    .close()
    .extrude(prism_length)
)

# Move the prism so its right-angle vertex aligns with the cube's (min,min,min) corner
# The triangle's right-angle is at (0,0,0), so extrude along +Z
# To align, move so that its origin coincides with the cube's (-cube_size/2, -cube_size/2, -cube_size/2)
prism = triangle.translate((-(cube_size/2), -(cube_size/2), -(cube_size/2)))

# Combine the two solids
result = cube.union(prism)

result.val().exportStl("MCTS_with_Const.stl")