import cadquery as cq
result = cq.Workplane('YZ').cylinder(height=1.5, radius=0.2204515).rotate((0,0,0), (0,1,0), 90)
result.val().exportStl('MCTS_with_Const.stl')