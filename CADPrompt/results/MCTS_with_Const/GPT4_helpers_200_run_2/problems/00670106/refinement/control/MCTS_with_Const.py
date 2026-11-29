import cadquery as cq
result = cq.Workplane("YZ").cylinder(height=1.5, radius=0.440903/2).rotate((0,0,0), (1,0,0), 90)
result = cq.Workplane("XY").cylinder(height=0.440903, radius=1.5/2).rotate((0,0,0),(0,1,0),90)
result.val().exportStl("MCTS_with_Const.stl")