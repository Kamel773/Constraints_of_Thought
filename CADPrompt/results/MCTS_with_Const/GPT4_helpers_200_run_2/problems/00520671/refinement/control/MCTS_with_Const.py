import cadquery as cq

base_diam = 1.5
base_height = 0.06
base = cq.Workplane('XY').circle(base_diam/2).extrude(base_height)

sec_diam = 0.75
sec_height = 0.375
sec_cyl = cq.Workplane('XY').circle(sec_diam/2).extrude(sec_height).translate((0, 0, base_height))

rect_length = 0.21
rect_width = 0.45
rect_height = base_height + 0.01
padding = 0.12

# Place rectangle on right side: from base edge, minus padding, minus rectangle length
x_left = (base_diam/2) - padding - rect_length
rect_center_x = x_left + rect_length/2
rect_center_y = 0
rect_center_z = rect_height/2

rect_cut = cq.Workplane('XY').center(rect_center_x, rect_center_y).rect(rect_length, rect_width).extrude(rect_height)

result = base.union(sec_cyl)
result = result.cut(rect_cut)

result.val().exportStl("MCTS_with_Const.stl")
