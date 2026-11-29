import cadquery as cq
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_d = 0.080357
wp = cq.Workplane('XY')
half_len = length / 2
half_wid = width / 2
main_rect = wp.rect(length - width, width).extrude(thickness)
# Left semi-circular end
left_circle = cq.Workplane('XY').center(-half_len + half_wid, 0).circle(half_wid).extrude(thickness)
# Right semi-circular end
right_circle = cq.Workplane('XY').center(half_len - half_wid, 0).circle(half_wid).extrude(thickness)
# Union all parts
plate = main_rect.union(left_circle).union(right_circle)
hole_offset = half_len - half_wid
holes = plate.faces('>Z').workplane().pushPoints([(-hole_offset, 0), (hole_offset, 0)]).hole(hole_d)
holes.val().exportStl("MCTS_with_CoT.stl")