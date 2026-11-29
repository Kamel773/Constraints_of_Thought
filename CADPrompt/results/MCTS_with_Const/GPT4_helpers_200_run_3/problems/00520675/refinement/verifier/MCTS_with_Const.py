import cadquery as cq
h = 0.6
d = 1.5
shell_thickness = 0.075
cyl = cq.Workplane('XY').circle(d/2).extrude(h)
shelled = cyl.faces('>Z').shell(-shell_thickness)
result = shelled.translate((0, 0, -h/2))
result.val().exportStl("MCTS_with_Const.stl")