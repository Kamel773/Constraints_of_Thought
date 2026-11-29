import cadquery as cq
import math

# Parameters
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921
square_rotation_deg = 45

# Compute the distance across flats for regular hexagon (needed for polygon side length)
# CadQuery's polygon() uses the circumscribed circle's diameter as the side length parameter.
# To get a hexagon with a given side length, the radius is side / (2*sin(pi/6)) = side/1.0
hex_radius = hex_side / (2 * math.sin(math.pi / 6))  # sin(30 deg) = 0.5, so this is hex_side / 1.0 = hex_side

# Draw and extrude the hexagonal base
result = (
    cq.Workplane('XY')
    .polygon(6, hex_side)  # polygon(n, sideLength) uses the given side length
    .extrude(hex_height)
)

# Draw and extrude the rotated square on top of the hexagon
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(square_side, square_side)
    .rotate((0, 0, 0), (0, 0, 1), square_rotation_deg)
    .extrude(square_height)
)

result.val().exportStl("MCTS_with_Const.stl")
