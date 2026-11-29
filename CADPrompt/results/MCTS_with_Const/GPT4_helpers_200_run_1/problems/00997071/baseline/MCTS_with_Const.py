import cadquery as cq
main_len = 0.636792
main_wid = 0.56638
main_h = 0.099057
side_rect_len = main_len + 2*0.113207
side_rect_wid = 0.141509
hole_dia = 0.318396
main_rec = cq.Workplane('XY').rect(main_len, main_wid).extrude(main_h)
left_rect = cq.Workplane('XY').center(0, -main_wid/2).rect(side_rect_len, side_rect_wid).extrude(main_h)
right_rect = cq.Workplane('XY').center(0, main_wid/2).rect(side_rect_len, side_rect_wid).extrude(main_h)
solid = main_rec.union(left_rect).union(right_rect)
result = solid.faces('<Z').workplane(centerOption='CenterOfMass').hole(hole_dia)
result.val().exportStl('MCTS_with_Const.stl')