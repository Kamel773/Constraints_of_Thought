import cadquery as cq
length = 0.345
width = 0.0024
base_height = 0.001
rod_x = 0.00375
rod_y = 0.0075
rod_z = 3 * length  # 1.035
base = cq.Workplane('XY').box(length, width, base_height)
rod_x_pos = -length/2 + rod_x/2
rod_y_pos = -width/2 + rod_y/2
rod_z_pos = base_height/2 + rod_z/2
rod = cq.Workplane('XY').transformed(offset=(rod_x_pos, rod_y_pos, rod_z_pos)).box(rod_x, rod_y, rod_z)
result = base.union(rod)
result.val().exportStl("MCTS_with_Const.stl")