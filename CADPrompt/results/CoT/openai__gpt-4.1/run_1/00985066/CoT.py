import cadquery as cq

# Parameters (all in meters)
col_length = 0.05       # Depth (Y) of columns
col_width = 0.35        # Width (X) of columns
col_height = 0.725      # Height (Z) of columns
hor_length = 1.175      # Width (X) of horizontal section
hor_width = 0.35        # Depth (Y) of horizontal section
hor_height = 0.025      # Height (Z) of horizontal section

# The table is upside-down, so columns go down from the horizontal bar
# We'll model the horizontal bar at the top, and columns extending below

# Horizontal bar: center at origin
table = cq.Workplane("XY").box(hor_length, hor_width, hor_height, centered=(True, True, False))

# Calculate X positions for the columns (left/right extremes of horizontal bar)
col_x_offset = (hor_length/2) - (col_width/2)
col_y_pos = 0  # same Y as bar
col_z_offset = -col_height  # columns go 'down' from bottom of horizontal bar

# Left column
left_col = (
    cq.Workplane("XY")
    .transformed(offset=( -col_x_offset, 0, -col_height ))
    .box(col_width, col_length, col_height, centered=(True, False, False))
)

# Right column
right_col = (
    cq.Workplane("XY")
    .transformed(offset=( col_x_offset, 0, -col_height ))
    .box(col_width, col_length, col_height, centered=(True, False, False))
)

# Combine all parts
u_table = table.union(left_col).union(right_col)

# Export to STL
u_table.val().exportStl("CoT.stl")