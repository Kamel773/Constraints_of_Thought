import cadquery as cq
cyl = cq.Workplane('XY').circle(1.5/2).extrude(0.6)
shell_cyl = cyl.faces('>Z').shell(-0.075)
result = shell_cyl.translate((0, 0, 0.6/2))
result.val().exportStl("MCTS_with_Const.stl")