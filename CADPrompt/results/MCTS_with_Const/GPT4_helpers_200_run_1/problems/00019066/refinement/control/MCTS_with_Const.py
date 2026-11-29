import cadquery as cq
base_length = 0.345
base_width = 0.0024
base_thickness = 0.001
rod_width = 0.00375
rod_depth = 0.0024
rod_height = 3 * base_length
base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)
rod_pos_x = -base_length/2 + rod_width/2
rod_pos_y = -base_width/2 + rod_depth/2
rod_pos_z = base_thickness
rod = cq.Workplane('XY').transformed(offset=(rod_pos_x, rod_pos_y, rod_pos_z)).box(rod_width, rod_depth, rod_height)
result = base.union(rod)
result.val().exportStl("MCTS_with_Const.stl")