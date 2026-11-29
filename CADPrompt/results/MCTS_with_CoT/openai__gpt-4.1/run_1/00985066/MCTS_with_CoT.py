import cadquery as cq

# Dimensions in meters
col_len = 0.05
col_wid = 0.35
col_height = 0.725
horiz_len = 1.175
horiz_wid = 0.35
horiz_height = 0.025

# The horizontal section (top of upside-down table)
horiz_center_y = 0
horiz_center_x = 0
horiz_center_z = col_height + horiz_height/2
horizontal = cq.Workplane("XY").box(horiz_len, horiz_wid, horiz_height).translate((horiz_center_x, horiz_center_y, horiz_center_z))

# Left column
left_col_center_x = -(horiz_len/2) + (col_len/2)
left_col_center_y = 0
left_col_center_z = col_height/2
left_column = cq.Workplane("XY").box(col_len, col_wid, col_height).translate((left_col_center_x, left_col_center_y, left_col_center_z))

# Right column
right_col_center_x = (horiz_len/2) - (col_len/2)
right_col_center_y = 0
right_col_center_z = col_height/2
right_column = cq.Workplane("XY").box(col_len, col_wid, col_height).translate((right_col_center_x, right_col_center_y, right_col_center_z))

# Combine all parts
result = left_column.union(right_column).union(horizontal)

result.val().exportStl("MCTS_with_CoT.stl")