import cadquery as cq
main_length = 1.1056
main_width = 1.22951
rect_length = 1.76342
rect_width = 0.368852
rect_height = 2 * rect_width
wp = cq.Workplane('XY')
profile = wp.rect(main_length, main_width)
left_x = -(main_length / 2 + rect_length / 2)
right_x = (main_length / 2 + rect_length / 2)
center_y = 0
profile = profile.union(
    cq.Workplane('XY').moveTo(left_x, center_y).rect(rect_length, rect_height)
).union(
    cq.Workplane('XY').moveTo(right_x, center_y).rect(rect_length, rect_height)
)
result = profile.extrude(0.122951)
result.val().exportStl("MCTS_with_CoT.stl")