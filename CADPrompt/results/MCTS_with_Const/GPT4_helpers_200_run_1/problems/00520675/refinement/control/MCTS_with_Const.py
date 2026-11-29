import cadquery as cq
height = 0.6
diameter = 1.5
shell_thickness = 0.075
radius = diameter / 2
cyl = cq.Workplane('XY').circle(radius).extrude(height)
cyl = cyl.faces('>Z').shell(-shell_thickness)
cyl = cyl.translate((0, 0, -height/2))
result = cyl
result.val().exportStl("MCTS_with_Const.stl")