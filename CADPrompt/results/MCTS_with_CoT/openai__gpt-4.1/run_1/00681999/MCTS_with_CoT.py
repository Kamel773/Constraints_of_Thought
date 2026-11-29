import cadquery as cq

rect_width = 0.75
rect_height = 0.5
cutout_size = 0.25
extrude_depth = 0.25

wp = cq.Workplane('XY').rect(rect_width, rect_height).extrude(extrude_depth)

cutout_center_x = 0
cutout_top_y = rect_height / 2
cutout_center_y = cutout_top_y - cutout_size/2

cutout = cq.Workplane('XY').center(cutout_center_x, cutout_center_y).rect(cutout_size, cutout_size).extrude(extrude_depth)

result = wp.cut(cutout)

result.val().exportStl("MCTS_with_CoT.stl")