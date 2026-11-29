import cadquery as cq
square_side = 0.02812
extrude_height = 0.75
result = cq.Workplane('XY').box(square_side, square_side, extrude_height, centered=(True, True, False))
result.val().exportStl('MCTS_with_Const.stl')