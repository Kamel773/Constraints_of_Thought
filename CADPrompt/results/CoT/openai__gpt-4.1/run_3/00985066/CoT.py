import cadquery as cq

# Dimensions (all in meters)
col_length = 0.05      # Depth of upright columns
col_width = 0.35       # Width of upright columns
col_height = 0.725     # Height of upright columns
hor_length = 1.175     # Length of horizontal section
hor_width = 0.35       # Width of horizontal section
hor_height = 0.025     # Height of horizontal section

# The horizontal section sits atop the columns and spans the width
# We'll assemble three parts: left column, right column, and top (horizontal section)

# Left upright column (positioned leftmost)
left_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate(((hor_length/2 - col_length/2), 0, col_height/2))
)

# Right upright column (positioned rightmost)
right_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((-(hor_length/2 - col_length/2), 0, col_height/2))
)

# Top horizontal section
horizontal = (
    cq.Workplane("XY")
    .box(hor_length, hor_width, hor_height)
    .translate((0, 0, col_height + hor_height/2))
)

# Combine all parts
u_shape = left_col.union(right_col).union(horizontal)

# Export to STL
u_shape.val().exportStl("CoT.stl")
