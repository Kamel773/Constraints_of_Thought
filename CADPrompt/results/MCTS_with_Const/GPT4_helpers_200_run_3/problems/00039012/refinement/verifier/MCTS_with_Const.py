import cadquery as cq
inner_dia = 0.70248
pipe_height = 0.75
flange_outer_dia = 0.825
flange_thickness = 0.01125
pipe_shell = cq.Workplane("XY").circle(inner_dia / 2).extrude(pipe_height)
flange = cq.Workplane("XY").circle(flange_outer_dia / 2).circle(inner_dia / 2).extrude(flange_thickness)
result = flange.union(pipe_shell.translate((0, 0, flange_thickness)))
result.val().exportStl("MCTS_with_Const.stl")