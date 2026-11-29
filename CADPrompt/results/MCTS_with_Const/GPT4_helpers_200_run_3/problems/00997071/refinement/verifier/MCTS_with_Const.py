import cadquery as cq

main_length = 0.636792
main_width = 0.56638
main_height = 0.099057
side_tab_length = main_length + 0.113207 * 2
side_tab_width = 0.141509
hole_diameter = 0.318396

main_rect = cq.Workplane('XY').rect(main_length, main_width).extrude(main_height)
left_tab_center_x = -main_length / 2
left_tab = cq.Workplane('XY').center(left_tab_center_x, 0).rect(side_tab_length, side_tab_width).extrude(main_height)
right_tab_center_x = main_length / 2
right_tab = cq.Workplane('XY').center(right_tab_center_x, 0).rect(side_tab_length, side_tab_width).extrude(main_height)

result = main_rect.union(left_tab).union(right_tab)
result = result.faces('>Z').workplane(centerOption="CenterOfMass").hole(hole_diameter)

result.val().exportStl("MCTS_with_Const.stl")