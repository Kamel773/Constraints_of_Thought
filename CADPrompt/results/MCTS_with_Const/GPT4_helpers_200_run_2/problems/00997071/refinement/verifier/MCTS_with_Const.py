import cadquery as cq
main_length = 0.636792
main_width = 0.56638
side_rect_length = main_length + 0.113207 * 2
side_rect_width = 0.141509
thickness = 0.099057
hole_diameter = 0.318396
wp = cq.Workplane('XY')
main_rect = wp.rect(main_length, main_width).extrude(thickness)
side_offset_y = (main_width / 2) + (side_rect_width / 2)
left_rect = cq.Workplane('XY').rect(side_rect_length, side_rect_width).translate((0, side_offset_y, 0)).extrude(thickness)
right_rect = cq.Workplane('XY').rect(side_rect_length, side_rect_width).translate((0, -side_offset_y, 0)).extrude(thickness)
result = main_rect.union(left_rect).union(right_rect)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")