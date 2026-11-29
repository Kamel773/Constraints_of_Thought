import cadquery as cq
import math
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921
result = cq.Workplane('XY').polygon(6, 2 * hex_side * math.sin(math.pi / 6)).extrude(hex_height)
result = result.faces('>Z').workplane().rect(square_side, square_side).rotate((0, 0, 0), (0, 0, 1), 45).extrude(square_height)
result.val().exportStl("MCTS_with_CoT.stl")