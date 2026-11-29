import cadquery as cq
length = 0.75
width = 0.75
height = 0.1875
thickness = 0.25
outer = cq.Workplane('XY').rect(length, width).extrude(height)
inner = cq.Workplane('XY').rect(length - thickness, width - thickness).extrude(height)
result = outer.cut(inner)
result.val().exportStl("MCTS_with_Const.stl")