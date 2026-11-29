import cadquery as cq

# Dimensions (in meters)
horiz_length = 1.175
horiz_width = 0.35
horiz_height = 0.025

col_length = 0.05
col_width = 0.35
col_height = 0.725

# Calculate positions for columns (upright legs)
half_horiz_length = horiz_length / 2
half_col_length = col_length / 2

# Create the top horizontal section (tabletop)
result = (
    cq.Workplane("XY")
    .rect(horiz_length, horiz_width)
    .extrude(horiz_height)
)

# Left column (leg)
left_col_center_x = -half_horiz_length + half_col_length
result = (
    result.union(
        cq.Workplane("XY")
        .center(left_col_center_x, 0)
        .rect(col_length, col_width)
        .extrude(col_height)
    )
)

# Right column (leg)
right_col_center_x = half_horiz_length - half_col_length
result = (
    result.union(
        cq.Workplane("XY")
        .center(right_col_center_x, 0)
        .rect(col_length, col_width)
        .extrude(col_height)
    )
)

# Export as STL
result.val().exportStl("MCTS.stl")