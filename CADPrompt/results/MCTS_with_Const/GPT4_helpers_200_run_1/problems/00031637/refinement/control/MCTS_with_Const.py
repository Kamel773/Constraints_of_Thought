import cadquery as cq
length = 1.05964
width = 0.56859
height = 0.26362
cut_length = length / 4
cut_width = width
cut_height = height * 0.75
base = cq.Workplane("XY").box(length, width, height)
cut_x = (length / 2) - (cut_length / 2)
cut_y = 0
cut_z = (height / 2) - (cut_height / 2)
cut = cq.Workplane("XY").transformed(offset=(cut_x, cut_y, cut_z)).box(cut_length, cut_width, cut_height)
result = base.cut(cut)
result.val().exportStl("MCTS_with_Const.stl")