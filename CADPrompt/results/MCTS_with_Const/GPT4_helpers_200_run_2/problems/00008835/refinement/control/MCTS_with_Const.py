import cadquery as cq
square_side = 0.02812
extrude_height = 0.75
result = cq.Workplane('XY').rect(square_side, square_side).extrude(extrude_height)
result.val().exportStl('MCTS_with_Const.stl')