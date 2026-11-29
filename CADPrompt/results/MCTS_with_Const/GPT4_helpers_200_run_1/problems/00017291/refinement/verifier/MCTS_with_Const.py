import cadquery as cq

# Dimensions
cube_size = 0.747683
prism_base = 0.498375
prism_height = 0.498375
prism_length = cube_size  # Extrude along X to match cube's length

# Create the cube (centered at origin)
cube = cq.Workplane("XY").box(cube_size, cube_size, cube_size)

# Create right triangle profile in YZ (at origin)
triangle_profile = (
    cq.Workplane("YZ")
    .polyline([
        (0, 0),
        (prism_base, 0),
        (0, prism_height),
        (0, 0)
    ])
    .close()
)
# Extrude along X axis
prism = triangle_profile.extrude(prism_length)

# Position the prism so that:
#   - Its X=0 face aligns with cube's min X (-cube_size/2)
#   - Its Y=0 edge aligns with cube's min Y (-cube_size/2)
#   - Its Z=0 edge aligns with cube's min Z (-cube_size/2)
# Thus, shift by (-cube_size/2, -cube_size/2, -cube_size/2)
prism = prism.translate(( -cube_size/2, -cube_size/2, -cube_size/2 ))

# Union both shapes for output (per request)
result = cube.union(prism)

result.val().exportStl("MCTS_with_Const.stl")
