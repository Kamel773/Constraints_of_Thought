import cadquery as cq
cyl_diameter = 0.6
cyl_height = 1.5
cut_length = 0.235
cut_width = cyl_diameter
cut_height = 0.292
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)
cut_center_x = 0
cut_center_y = 0
cut_center_z = cyl_height - (cut_height / 2)
cut_box = cq.Workplane('XY').box(cut_length, cut_width, cut_height).translate((cut_center_x, cut_center_y, cut_center_z))
result = result.cut(cut_box)
result.val().exportStl("MCTS_with_Const.stl")