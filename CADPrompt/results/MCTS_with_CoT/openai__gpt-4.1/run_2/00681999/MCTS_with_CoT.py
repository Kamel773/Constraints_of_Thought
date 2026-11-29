import cadquery as cq
rect_width = 0.75
rect_height = 0.5
sq_size = 0.25
sq_top_center_x = 0.0
sq_top_center_y = rect_height / 2
sq_center_y = sq_top_center_y - sq_size / 2
# Extrude the rectangle first to get a solid
base = cq.Workplane('XY').rect(rect_width, rect_height).extrude(0.25)
# Cut the square hole from the solid
result = base.faces('>Z').workplane().center(sq_top_center_x, sq_center_y).rect(sq_size, sq_size).cutBlind(-0.25)
result.val().exportStl("MCTS_with_CoT.stl")