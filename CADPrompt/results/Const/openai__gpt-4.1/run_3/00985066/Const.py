import cadquery as cq

# Units: meters
# Dimensions
column_length = 0.05        # Depth (front to back)
column_width = 0.35         # Width (left to right)
column_height = 0.725       # Height
horizontal_length = 1.175   # Total span between outer faces of columns
horizontal_width = 0.35     # Same as column width
horizontal_height = 0.025   # Thickness of the top connecting section

# Calculate positions
# The left and right columns are at the ends of the horizontal section, flush with the outer faces.
# Place origin at the bottom face center of the 'U' (table legs).

# X axis: left (-) to right (+)
# Y axis: front (-) to back (+)
# Z axis: bottom (0) to top (+)

# Horizontal section is on top, columns stand below it.

# Left column center X
left_col_cx = -(horizontal_length/2) + (column_length/2)
# Right column center X
right_col_cx = (horizontal_length/2) - (column_length/2)

# All parts centered in Y
cy = 0

# Columns bottom at z=0
col_cz = column_height/2

# Horizontal section sits directly atop the columns,
# its bottom at z=column_height, so its center Z is:
horiz_cz = column_height + (horizontal_height/2)

# Horizontal section centered in X
horiz_cx = 0

# Build left column
left_column = (
    cq.Workplane("XY")
    .center(left_col_cx, cy)
    .box(column_length, column_width, column_height, centered=(True, True, False))
)

# Build right column
right_column = (
    cq.Workplane("XY")
    .center(right_col_cx, cy)
    .box(column_length, column_width, column_height, centered=(True, True, False))
)

# Build horizontal section
horizontal_section = (
    cq.Workplane("XY")
    .center(horiz_cx, cy)
    .transformed(offset=(0, 0, column_height))
    .box(horizontal_length, horizontal_width, horizontal_height, centered=(True, True, False))
)

# Combine all parts
result = left_column.union(right_column).union(horizontal_section)

# Export to STL
result.val().exportStl("Const.stl")