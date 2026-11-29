import cadquery as cq
length = 0.75
width = 0.75
height = 0.1875
leg_thickness = 0.25
outer = cq.Workplane("XY").rect(length, width).extrude(height)
inner_length = length - leg_thickness
inner_width = width - leg_thickness
inner = cq.Workplane("XY").rect(inner_length, inner_width).translate((leg_thickness/2, leg_thickness/2, 0)).extrude(height)
l_shape = outer.cut(inner)
l_shape.val().exportStl("MCTS_with_CoT.stl")