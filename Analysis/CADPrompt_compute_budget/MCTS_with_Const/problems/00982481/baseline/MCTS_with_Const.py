import cadquery as cq
cyl_diam = 0.681818
cyl_height = 0.681818
upper_diam = 1.5
upper_height = 0.252273
result = cq.Workplane('XY').circle(cyl_diam/2).extrude(cyl_height)
result = result.workplane(offset=cyl_height).circle(upper_diam/2).extrude(upper_height)
result.val().exportStl("MCTS_with_Const.stl")