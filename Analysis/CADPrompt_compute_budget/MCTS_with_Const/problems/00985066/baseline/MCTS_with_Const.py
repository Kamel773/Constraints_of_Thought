import cadquery as cq

# Dimensions (all in meters)
col_length = 0.05  # X (thickness of upright column)
col_width = 0.35   # Y (width of upright column)
horiz_length = 1.175  # X (length of horizontal section)
horiz_width = 0.35    # Y (width of horizontal section)
col_height = 0.725    # Z (extrusion height of columns)
horiz_height = 0.025  # Z (extrusion height of horizontal section)

# The U-shape is sketched on the XY plane, with the open end facing negative Y.
# We'll place the left upright at (0,0), the right upright at (horiz_length - col_length,0)

# Left column rectangle (upright)
left_col = cq.Workplane("XY").rect(col_length, col_width).extrude(col_height)

# Right column rectangle (upright)
right_col = (
    cq.Workplane("XY")
    .transformed(offset=(horiz_length - col_length, 0, 0))
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Horizontal section rectangle (top bar)
horiz_section = (
    cq.Workplane("XY")
    .transformed(offset=(col_length, 0, col_height - horiz_height))
    .rect(horiz_length - 2 * col_length, horiz_width)
    .extrude(horiz_height)
)

# Combine all parts into one solid (union)
result = left_col.union(right_col).union(horiz_section)

result.val().exportStl("MCTS_with_Const.stl")
