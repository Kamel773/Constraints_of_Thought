import cadquery as cq
base_length = 1.1056
base_width = 1.22951
side_rect_length = 1.76342
side_rect_width = 0.368852
side_rect_height = 2 * side_rect_width
extrude_depth = 0.122951
left_rect_center_x = -base_length / 2 - (side_rect_length / 2)
right_rect_center_x = base_length / 2 + (side_rect_length / 2)
main_rect_wire = cq.Workplane("XY").rect(base_length, base_width)
left_rect_wire = cq.Workplane("XY").center(left_rect_center_x, 0).rect(side_rect_length, side_rect_height, centered=True)
right_rect_wire = cq.Workplane("XY").center(right_rect_center_x, 0).rect(side_rect_length, side_rect_height, centered=True)
profile = main_rect_wire.union(left_rect_wire).union(right_rect_wire)
solid = profile.extrude(extrude_depth)
solid.val().exportStl("MCTS_with_CoT.stl")