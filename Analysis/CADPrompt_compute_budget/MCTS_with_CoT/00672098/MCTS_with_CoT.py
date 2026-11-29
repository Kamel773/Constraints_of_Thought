import cadquery as cq
base_length = 0.337772
base_width = 0.75
base_height = 0.021792
margin = 0.01816
result = cq.Workplane("XY").box(base_length, base_width, base_height)
cut_length = base_length - 2 * margin
cut_width = base_width - margin
cut_height = base_height + 1e-3
cut_y_offset = (margin - (base_width - cut_width) / 2)
cut_shape = cq.Workplane("XY").transformed(offset=(0, cut_y_offset, 0.0)).rect(cut_length, cut_width).extrude(cut_height)
result = result.cut(cut_shape)
extrude_amount = 0.01
final = result.faces("<Z").workplane().rect(base_length, base_width).extrude(extrude_amount)
final.val().exportStl("MCTS_with_CoT.stl")