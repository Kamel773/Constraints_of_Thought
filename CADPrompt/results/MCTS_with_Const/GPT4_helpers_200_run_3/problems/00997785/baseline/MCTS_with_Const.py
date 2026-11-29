import cadquery as cq
import math

# Parameters
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921
square_rotation_deg = 45

# Draw and extrude the hexagonal base
result = (
    cq.Workplane('XY')
    .polygon(6, 2 * hex_side * math.sin(math.pi/6)) # side length to circumscribed radius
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