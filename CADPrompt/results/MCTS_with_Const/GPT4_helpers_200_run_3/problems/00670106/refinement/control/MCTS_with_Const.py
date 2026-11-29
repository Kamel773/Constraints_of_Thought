import cadquery as cq
result = cq.Workplane(origin=(0, 0, 0)).circle(0.75).extrude(0.440903).rotate((0,0,0), (0,1,0), 90)
result.val().exportStl("MCTS_with_Const.stl")