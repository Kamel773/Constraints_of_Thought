import cadquery as cq

# Dimensions in meters
col_length = 0.05
col_width = 0.35
col_height = 0.725
horz_length = 1.175
horz_width = 0.35
horz_height = 0.025

# Spacing between the insides of the columns
gap_between_columns = horz_length - 2 * col_length

# The origin is at the center of the horizontal section
# Place columns at ends of the horizontal section
col_y = 0
col1_x = - (horz_length / 2) + (col_length / 2)
col2_x = (horz_length / 2) - (col_length / 2)

# Extrude upright columns
col1 = cq.Workplane("XY").center(col1_x, col_y).rect(col_length, col_width).extrude(col_height)
col2 = cq.Workplane("XY").center(col2_x, col_y).rect(col_length, col_width).extrude(col_height)

# Extrude horizontal (tabletop) section, sitting on top of columns
top_z = col_height  # The tabletop sits exactly on top of the columns
horizontal = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(horz_length, horz_width)
    .extrude(horz_height)
    .translate((0, 0, top_z))
)

# Union all parts
result = col1.union(col2).union(horizontal)

result.val().exportStl("MCTS_with_CoT.stl")