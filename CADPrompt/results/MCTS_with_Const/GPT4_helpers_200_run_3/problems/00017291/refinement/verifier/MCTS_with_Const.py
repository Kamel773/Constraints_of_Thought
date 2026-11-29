import cadquery as cq

cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size

cube = cq.Workplane('XY').box(cube_size, cube_size, cube_size)

triangle_profile = [
    (0, 0),
    (prism_base, 0),
    (0, prism_height),
    (0, 0)
]
triangle = cq.Workplane('XY').polyline(triangle_profile).close().extrude(prism_length)

# By default, triangle extrudes along +Z from (0,0,0)
# To align two edges of the triangular prism with the cube's min-min-min corner:
# The cube is centered at (0,0,0) and extends from (-cube_size/2, -cube_size/2, -cube_size/2)
# The triangular prism's right angle is at (0,0,0), and it is extruded along +Z. 
# We'll place its right angle at the cube's (-cube_size/2, -cube_size/2, -cube_size/2)
prism = triangle.translate((-(cube_size/2), -(cube_size/2), -(cube_size/2)))

result = cube.union(prism)

result.val().exportStl("MCTS_with_Const.stl")
