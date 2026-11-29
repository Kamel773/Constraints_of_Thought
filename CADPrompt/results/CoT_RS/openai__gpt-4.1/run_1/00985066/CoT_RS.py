import cadquery as cq

# Parameters (in meters)
col_length = 0.05       # Thickness of upright columns
col_width = 0.35        # Width (front to back) of columns and horizontal section
horiz_length = 1.175    # Length of the horizontal section
horiz_height = 0.025    # Height of the horizontal section
col_height = 0.725      # Height of the upright columns

# Calculate spacing
# We'll assemble the U-shape such that the columns are at the ends of the horizontal bar
# The columns will be attached at the two ends of the horizontal bar

# The overall width of the U (x-direction) is horiz_length
overall_length = horiz_length
# The overall depth (y-direction) is col_width
# The overall height (z-direction) is col_height + horiz_height

# Horizontal section (top bar)
horiz_bar = (
    cq.Workplane("XY")
    .box(horiz_length, col_width, horiz_height)
    .translate((0, 0, col_height + horiz_height/2))
)

# Left upright column
left_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((-(horiz_length/2 - col_length/2), 0, col_height/2))
)

# Right upright column
right_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate(((horiz_length/2 - col_length/2), 0, col_height/2))
)

# Combine all parts
u_shape = horiz_bar.union(left_col).union(right_col)

# Export as STL
u_shape.val().exportStl("CoT_RS.stl")