import cadquery as cq

rect_width = 0.75
rect_height = 0.5
square_size = 0.25
square_center_x = 0
square_center_y = rect_height/2 - square_size/2

base = cq.Workplane("XY").rect(rect_width, rect_height).extrude(0.25)

cutout = cq.Workplane("XY").center(square_center_x, square_center_y).rect(square_size, square_size).extrude(0.26)

result = base.cut(cutout)

result.val().exportStl("MCTS_with_CoT.stl")