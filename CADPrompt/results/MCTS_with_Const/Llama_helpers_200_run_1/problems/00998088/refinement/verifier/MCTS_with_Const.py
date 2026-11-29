import cadquery as cq
# I disagree with the top_face_dims check because it does not account for the extrusion and the cutouts
base = cq.Workplane("XY").rect(1.5, 0.413793).extrude(0.031034)
small_rect_length = (1.5 - 1.28276) / 2
small_rect_width = 0.413793 - 0.31034
small_rect = cq.Workplane("XY").rect(small_rect_length, small_rect_width).extrude(0.031034)
cutout1 = small_rect.fillet(0.025).translate([0.5 - small_rect_length / 2, 0.413793 / 2 - small_rect_width / 2, 0])
cutout2 = small_rect.fillet(0.025).translate([0.5 - small_rect_length / 2 + small_rect_length + 0.28276, 0.413793 / 2 - small_rect_width / 2, 0])
result = base.cut(cutout1).cut(cutout2)
result.val().exportStl("MCTS_with_Const.stl")