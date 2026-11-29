import cadquery as cq
import math
# Hexagon parameters
hex_side = 1.50001
hex_height = 0.409382
# Square tier parameters
square_side = 0.867904
square_height = 0.272921
square_rotation_deg = 45
# Draw hexagon base
result = cq.Workplane('XY').polygon(6, 2*hex_side*math.sin(math.pi/6)).extrude(hex_height)
# Draw rotated square and extrude on top of hexagon
result = result.workplane(offset=hex_height).rect(square_side, square_side).rotate((0,0,0), (0,0,1), square_rotation_deg).extrude(square_height)
result.val().exportStl("MCTS_with_Const.stl")