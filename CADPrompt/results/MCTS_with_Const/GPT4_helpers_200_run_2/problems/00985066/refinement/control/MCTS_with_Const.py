import cadquery as cq
col_length = 0.05
col_width = 0.35
horiz_length = 1.175
horiz_width = 0.35
col_height = 0.725
horiz_height = 0.025
half_horiz = horiz_length / 2
half_col = col_width / 2
half_horiz_w = horiz_width / 2
# Create the horizontal section (the table 'top', at the bottom since it's upside-down)
base = (
    cq.Workplane("XY")
    .rect(horiz_length, horiz_width)
    .extrude(horiz_height)
)
# Positions for the columns
left_x = -half_horiz + col_length/2
right_x = half_horiz - col_length/2
# Create left column (upright leg)
left_col = (
    cq.Workplane("XY")
    .rect(col_length, col_width)
    .translate((left_x, 0, col_height/2 + horiz_height))
    .extrude(col_height)
)
# Create right column (upright leg)
right_col = (
    cq.Workplane("XY")
    .rect(col_length, col_width)
    .translate((right_x, 0, col_height/2 + horiz_height))
    .extrude(col_height)
)
# Combine all parts
result = base.union(left_col).union(right_col)
result.val().exportStl("MCTS_with_Const.stl")
