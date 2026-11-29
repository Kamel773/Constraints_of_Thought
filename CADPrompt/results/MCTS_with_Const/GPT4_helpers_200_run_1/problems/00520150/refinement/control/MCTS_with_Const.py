import cadquery as cq
length = 0.75
width = 0.75
height = 0.1875
thickness = 0.25
outer = cq.Workplane("XY").rect(length, width).extrude(height)
inner = cq.Workplane("XY").rect(length - thickness, width - thickness).translate((thickness/2, thickness/2, 0)).extrude(height)
l_profile = outer.cut(inner)
result = l_profile
result.val().exportStl("MCTS_with_Const.stl")