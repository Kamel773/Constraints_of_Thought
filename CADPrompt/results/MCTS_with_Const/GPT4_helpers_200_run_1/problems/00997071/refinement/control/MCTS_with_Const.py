import cadquery as cq
main_len = 0.636792
main_wid = 0.56638
main_h = 0.099057
side_rect_len = main_len + 2*0.113207
side_rect_wid = 0.141509
hole_dia = 0.318396
wp = cq.Workplane('XY')
main_profile = wp.rect(main_len, main_wid).close()
top_rect = wp.center(0, (main_wid/2) + (side_rect_wid/2)).rect(side_rect_len, side_rect_wid).close()
bot_rect = wp.center(0, -((main_wid/2) + (side_rect_wid/2))).rect(side_rect_len, side_rect_wid).close()
all_profile = main_profile.union(top_rect, combine=True).union(bot_rect, combine=True)
all_face = all_profile.consolidateWires().close().faces().val()
solid = cq.Workplane('XY').add(all_face).extrude(main_h)
result = solid.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_dia)
result.val().exportStl('MCTS_with_Const.stl')