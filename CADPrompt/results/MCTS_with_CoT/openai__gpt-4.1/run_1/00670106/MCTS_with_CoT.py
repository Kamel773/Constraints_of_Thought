import cadquery as cq
result = cq.Workplane('XY').cylinder(height=0.440903, radius=1.5/2)
result.val().exportStl('MCTS_with_CoT.stl')