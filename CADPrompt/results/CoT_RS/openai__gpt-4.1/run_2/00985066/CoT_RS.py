import cadquery as cq

# Dimensions (in meters)
col_length = 0.05      # column thickness (front-back)
col_width = 0.35       # column width (side-to-side)
col_height = 0.725     # column height

horiz_length = 1.175   # horizontal part length (side-to-side)
horiz_width = 0.35     # horizontal part thickness (front-back)
horiz_height = 0.025   # horizontal part height

# The horizontal part sits atop the columns. The columns are at the ends.
# The U is upside-down: columns extend down from the ends of the horizontal beam.
# Let's make the columns flush with the horizontal beam's sides and front/back faces.

# Start with the horizontal top (the 'table top', upside down)
horiz = (
    cq.Workplane("XY")
    .box(horiz_length, horiz_width, horiz_height)
    .translate((0, 0, col_height + horiz_height/2))
)

# Left column
left_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((-horiz_length/2 + col_length/2, 0, col_height/2))
)

# Right column
right_col = (
    cq.Workplane("XY")
    .box(col_length, col_width, col_height)
    .translate((horiz_length/2 - col_length/2, 0, col_height/2))
)

# Combine all parts to make the upside-down table
result = horiz.union(left_col).union(right_col)

# Export to STL
result.val().exportStl("CoT_RS.stl")
