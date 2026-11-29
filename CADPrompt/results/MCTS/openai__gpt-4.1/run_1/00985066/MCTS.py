import cadquery as cq

# All units in meters
# Dimensions
col_len = 0.05      # Length (along X) of columns
col_width = 0.35    # Width (along Y) of columns
col_height = 0.725  # Height (Z) of columns

horiz_len = 1.175   # Length (along X) of horizontal section
horiz_width = 0.35  # Width (along Y) of horizontal section
horiz_height = 0.025 # Height (Z) of horizontal section

# Calculate positions
half_horiz_len = horiz_len / 2
half_col_len = col_len / 2
col_offset = (horiz_len - 2*col_len) / 2  # Distance from center to column center

# Start with an empty workplane
result = cq.Workplane("XY")

# Left column (vertical upright)
left_col_center_x = -col_offset - (horiz_len/2 - col_offset - half_col_len)
result = result.box(col_len, col_width, col_height, 
                   centered=(True, True, False))\
    .translate(( - (horiz_len/2 - col_offset - half_col_len), 0, 0 ))

# Right column (vertical upright)
right_col_center_x = (horiz_len/2 - col_offset - half_col_len)
result = result.union(
    cq.Workplane("XY")
    .box(col_len, col_width, col_height, centered=(True, True, False))
    .translate((right_col_center_x, 0, 0))
)

# Horizontal section (tabletop) -- sits on top of the columns
horiz_center_z = col_height
result = result.union(
    cq.Workplane("XY")
    .box(horiz_len, horiz_width, horiz_height, centered=(True, True, False))
    .translate((0, 0, horiz_center_z))
)

# Export as STL
result.val().exportStl("MCTS.stl")