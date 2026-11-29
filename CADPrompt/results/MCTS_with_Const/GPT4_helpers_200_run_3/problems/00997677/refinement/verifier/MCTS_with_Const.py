import cadquery as cq

base_length = 1.5
base_width = 0.75
base_thickness = 0.034954
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864
col_y = 0
col_x_offset = (base_length / 2) - margin - (col_length / 2)
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_thickness)
col1 = cq.Workplane("XY").center(-col_x_offset, col_y).rect(col_length, col_width).extrude(col_height)
col2 = cq.Workplane("XY").center(col_x_offset, col_y).rect(col_length, col_width).extrude(col_height)
result = base.union(col1).union(col2)
result = result.translate((0, 0, -base_thickness))
result.val().exportStl("MCTS_with_Const.stl")