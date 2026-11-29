import cadquery as cq
import math
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921
square_rotation_deg = 45
hex_radius = hex_side
result = cq.Workplane('XY').polygon(6, hex_radius).extrude(hex_height)
square = (
    cq.Workplane('XY')
    .rect(square_side, square_side)
    .rotate((0,0,0), (0,0,1), square_rotation_deg)
    .extrude(square_height)
    .translate((0, 0, hex_height))
)
result = result.union(square)
result.val().exportStl("MCTS_with_Const.stl")