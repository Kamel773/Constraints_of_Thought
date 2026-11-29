import cadquery as cq
length = 0.345
width = 0.0024
base_thickness = 0.001
rod_x = 0.00375
rod_y = 0.0024
rod_z = 3 * length
result = cq.Workplane('XY').box(length, width, base_thickness)
rod_center_x = -length/2 + rod_x/2
rod_center_y = -width/2 + rod_y/2
rod_center_z = base_thickness/2 + rod_z/2
rod = cq.Workplane('XY').transformed(offset=(rod_center_x, rod_center_y, rod_center_z)).box(rod_x, rod_y, rod_z)
result = result.union(rod)
result.val().exportStl("MCTS_with_Const.stl")