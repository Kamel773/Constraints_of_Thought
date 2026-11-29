import cadquery as cq
base_length = 0.75
base_width = 0.75
base_height = 0.00195
rect2_length = 0.281257
rect2_width = 0.0625
rect2_height = base_height
base = cq.Workplane('XY').box(base_length, base_width, base_height)
rect2_center_x = base_length / 2 + rect2_length / 2
rect2_center_y = 0
rect2_center_z = 0  # Align base and rect2 at same Z
rect2 = cq.Workplane('XY').transformed(offset=(rect2_center_x, rect2_center_y, rect2_center_z)).box(rect2_length, rect2_width, rect2_height)
result = base.union(rect2)
result.val().exportStl("MCTS_with_Const.stl")