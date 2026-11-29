import cadquery as cq
result = cq.Workplane('XY').cylinder(0.440903, 1.5/2)
result.val().exportStl('MCTS_with_Const.stl')