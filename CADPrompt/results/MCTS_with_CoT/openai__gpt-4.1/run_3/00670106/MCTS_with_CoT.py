import cadquery as cq
result = cq.Workplane('XY').cylinder(0.440903, 0.75)
result.val().exportStl('MCTS_with_CoT.stl')