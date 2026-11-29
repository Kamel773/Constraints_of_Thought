import cadquery as cq

# Dimensions (in meters)
col_length = 0.05       # Length (thickness) of upright columns
col_width = 0.35        # Width of upright columns
col_height = 0.725      # Height of upright columns

hor_length = 1.175      # Length of horizontal section
hor_width = 0.35        # Width of horizontal section
hor_height = 0.025      # Height of horizontal section

# The 'U' shape will be oriented so that 'length' is along X, 'width' is along Y, and 'height' is along Z
# Place the left and right columns and the horizontal section on top

# Calculate positions
# The columns are at the short ends of the horizontal section
# The outer edges of the columns match the outer edges of the horizontal, so offset is (hor_length/2 - col_length/2)
col_x_offset = (hor_length/2) - (col_length/2)

# Start a new Workplane
# The 'center' argument is not valid for box() in newer CadQuery. Use .box() (centered by default; i.e., center=True for all axes), then .translate()

# Left column
left_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((-col_x_offset, 0, col_height/2))
)
# Right column
right_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((col_x_offset, 0, col_height/2))
)
# Horizontal section (top)
horizontal = (
    cq.Workplane("XY")
    .box(hor_length, hor_width, hor_height)
    .translate((0, 0, col_height + hor_height/2))
)

# Combine all parts
result = left_col.union(right_col).union(horizontal)

# Export as STL
result.val().exportStl("CoT.stl")
