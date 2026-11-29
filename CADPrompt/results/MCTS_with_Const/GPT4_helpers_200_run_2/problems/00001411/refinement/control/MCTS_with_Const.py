import cadquery as cq
radius = 0.014425
height = 1.5
result = cq.Workplane('XY').cylinder(height, radius)
result.val().exportStl('MCTS_with_Const.stl')