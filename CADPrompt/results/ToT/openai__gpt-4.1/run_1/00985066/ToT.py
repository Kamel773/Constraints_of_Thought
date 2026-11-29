import cadquery as cq

# Dimensions in meters
col_length = 0.05
col_width = 0.35
col_height = 0.725

horiz_length = 1.175
horiz_width = 0.35
horiz_height = 0.025

# Distance between outer edges of columns
u_outer_length = horiz_length

# The columns are at the ends of the U, so their centers are offset from the center by (u_outer_length/2 - col_length/2)
col_x_offset = (u_outer_length/2) - (col_length/2)

# Create the left column
left_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((-col_x_offset, 0, col_height/2))
)

# Create the right column
right_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((col_x_offset, 0, col_height/2))
)

# Create the horizontal section (on top, since the table is upside-down)
# The horizontal section sits atop the two columns
horiz_y = 0  # centered
horiz_z = col_height + horiz_height/2
horiz = (
    cq.Workplane("XY")
    .box(horiz_length, horiz_width, horiz_height)
    .translate((0, horiz_y, horiz_z))
)

# Combine all parts
u_shape = left_col.union(right_col).union(horiz)

# Export to STL
u_shape.val().exportStl("ToT.stl")