import cadquery as cq

# Dimensions in meters
col_length = 0.05
col_width = 0.35
col_height = 0.725

horiz_length = 1.175
horiz_width = 0.35
horiz_height = 0.025

# The horizontal section sits atop the two columns to form an upside-down 'U'
# Let's set the origin at the center of the base of the left column

# Create left column
left_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height, combine=False)
    .translate((0, 0, col_height / 2))
)

# Create right column (spaced apart by the horizontal section's length)
right_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height, combine=False)
    .translate((horiz_length - col_length, 0, col_height / 2))
)

# Create horizontal section
horiz_section = (
    cq.Workplane("XY")
    .box(horiz_length, horiz_width, horiz_height, combine=False)
    .translate((horiz_length / 2, 0, col_height + horiz_height / 2))
)

# Combine all parts
result = left_col.union(right_col).union(horiz_section)

# Export the result
result.val().exportStl("ToT.stl")