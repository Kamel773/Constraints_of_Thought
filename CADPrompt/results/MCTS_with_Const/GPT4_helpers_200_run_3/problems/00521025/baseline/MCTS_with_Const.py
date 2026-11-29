import cadquery as cq
length = 1.0
width = 0.1
height = 1.25
extra_height = 0.05
base = cq.Workplane('XY').box(length, width, height + extra_height)
hole_length = 0.5
hole_width = width + 0.01
hole_height = 0.075
hole_bottom_padding = 0.25
prism_total_height = height + extra_height
hole_center_z = -prism_total_height/2 + hole_bottom_padding + hole_height/2
cutout = cq.Workplane('XY').center(0, hole_center_z).box(hole_length, hole_width, hole_height)
result = base.cut(cutout)
result = result.translate((0.5, 0, 0.7))
result.val().exportStl("MCTS_with_Const.stl")