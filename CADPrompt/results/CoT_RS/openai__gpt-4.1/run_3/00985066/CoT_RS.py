import cadquery as cq

# Dimensions in meters
upright_length = 0.05      # Y direction (thickness of column)
upright_width = 0.35       # X direction (width of column)
horiz_length = 1.175       # X direction (length of horizontal section between columns)
horiz_width = 0.35         # Y direction (thickness of horizontal section)
upright_height = 0.725     # Z direction (height of columns)
horiz_height = 0.025       # Z direction (thickness of horizontal section)

# Calculate positions
# The U shape will be centered at (0,0) in XY plane
# Place the left and right columns at the ends of the horizontal section
col_offset_x = (horiz_length / 2) - (upright_width / 2)

# Build one upright column (left)
left_col = (
    cq.Workplane("XY")
    .box(upright_width, upright_length, upright_height)
    .translate((-col_offset_x, 0, upright_height / 2))
)

# Build the other upright column (right)
right_col = (
    cq.Workplane("XY")
    .box(upright_width, upright_length, upright_height)
    .translate((col_offset_x, 0, upright_height / 2))
)

# Build the horizontal section (top of the 'U')
horiz_section = (
    cq.Workplane("XY")
    .box(horiz_length, horiz_width, horiz_height)
    .translate((0, 0, upright_height + horiz_height / 2))
)

# Combine the three parts
u_shape = left_col.union(right_col).union(horiz_section)

# Export as STL
u_shape.val().exportStl("CoT_RS.stl")
