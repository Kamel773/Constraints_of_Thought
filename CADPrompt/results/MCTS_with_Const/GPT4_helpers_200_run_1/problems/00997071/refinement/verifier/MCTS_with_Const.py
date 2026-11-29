import cadquery as cq
main_len = 0.636792
main_wid = 0.56638
main_h = 0.099057
side_rect_len = main_len + 2*0.113207
side_rect_wid = 0.141509
hole_dia = 0.318396
wp = cq.Workplane('XY')
# Make main rectangle solid
base = wp.rect(main_len, main_wid).extrude(main_h)
# Make side rectangles as solids
side1 = cq.Workplane('XY').rect(side_rect_len, side_rect_wid).translate((0, (main_wid/2) + (side_rect_wid/2), 0)).extrude(main_h)
side2 = cq.Workplane('XY').rect(side_rect_len, side_rect_wid).translate((0, -((main_wid/2) + (side_rect_wid/2)), 0)).extrude(main_h)
# Union all three solids
unioned = base.union(side1).union(side2)
# Add central hole
result = unioned.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_dia)
result.val().exportStl('MCTS_with_Const.stl')