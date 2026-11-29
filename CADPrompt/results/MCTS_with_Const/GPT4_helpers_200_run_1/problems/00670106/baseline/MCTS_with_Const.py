import cadquery as cq
result = cq.Workplane('XY').cylinder(height=0.440903, radius=0.75)
result.val().exportStl('MCTS_with_Const.stl')