import cadquery as cq
main_length = 0.636792
main_width = 0.56638
side_rect_length = 0.636792 + 0.113207 * 2
side_rect_width = 0.141509
thickness = 0.099057
hole_diameter = 0.318396
wp = cq.Workplane('XY')
main = wp.rect(main_length, main_width).extrude(thickness)
side_y = main_width / 2
side1 = cq.Workplane('XY').center(0, side_y).rect(side_rect_length, side_rect_width).extrude(thickness)
side2 = cq.Workplane('XY').center(0, -side_y).rect(side_rect_length, side_rect_width).extrude(thickness)
result = main.union(side1).union(side2)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")