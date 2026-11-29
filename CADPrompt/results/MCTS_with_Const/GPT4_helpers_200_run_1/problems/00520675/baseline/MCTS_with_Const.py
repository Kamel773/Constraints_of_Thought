import cadquery as cq
height = 0.6
diameter = 1.5
shell_thickness = 0.075
radius = diameter / 2
result = cq.Workplane('XY').circle(radius).extrude(height)
result = result.shell(-shell_thickness)
result.val().exportStl("MCTS_with_Const.stl")