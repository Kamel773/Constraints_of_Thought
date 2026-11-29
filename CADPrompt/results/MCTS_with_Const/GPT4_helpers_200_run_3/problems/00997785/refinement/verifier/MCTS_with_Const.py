import cadquery as cq
import math

hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921
square_rotation_deg = 45

# Calculate hexagon radius from side length
hex_radius = hex_side / (2 * math.sin(math.pi / 6))

# Hexagon base
result = (
    cq.Workplane('XY')
    .polygon(6, hex_radius)
    .extrude(hex_height)
)

# Rotated square on top
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(square_side, square_side)
    .rotate((0, 0, 0), (0, 0, 1), square_rotation_deg)
    .extrude(square_height)
)

result.val().exportStl("MCTS_with_Const.stl")
