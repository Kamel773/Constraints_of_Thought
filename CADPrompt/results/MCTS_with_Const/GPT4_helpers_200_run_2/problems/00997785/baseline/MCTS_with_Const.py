import cadquery as cq
import math

# Hexagon parameters
hex_side = 1.50001
hex_height = 0.409382

# Calculate hexagon radius (distance from center to vertex)
hex_radius = hex_side / (2 * math.sin(math.pi / 6))

# Create base hexagon, centered at (0,0), extruded upward
result = (
    cq.Workplane('XY')
    .polygon(6, 2 * hex_radius)
    .extrude(hex_height)
)

# Square parameters
sq_side = 0.867904
sq_height = 0.272921

# Create square, centered, rotated 45 degrees, extruded upwards from top of hexagon
result = (
    result
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .rect(sq_side, sq_side)
    .rotate((0, 0, 0), (0, 0, 1), 45)
    .extrude(sq_height)
)

result.val().exportStl("MCTS_with_Const.stl")