import cadquery as cq

# Dimensions (in meters)
col_length = 0.05
col_width = 0.35
col_height = 0.725
horiz_length = 1.175
horiz_width = 0.35
horiz_height = 0.025

# The base of the 'U' will be at Z = col_height (top of columns)
# Columns are on the ends of the 'U'
# We will construct as a single solid using cutouts

# Overall bounding box for the U shape
u_total_length = horiz_length + 2 * col_length
u_total_width = col_width
u_total_height = col_height + horiz_height

# Start with a full block
u_block = (
    cq.Workplane("XY")
    .box(u_total_length, u_total_width, u_total_height, centered=(False, True, False))
)

# Cut out the center to form the U shape
# Cut starts above the columns, at Z=0, extends upward for col_height (columns only)
# The cutout leaves the two columns on the left and right
cutout = (
    cq.Workplane("XY")
    .transformed(offset=(col_length, 0, 0))
    .box(horiz_length, col_width - 1e-6, col_height, centered=(False, True, False))
)

u_shape = u_block.cut(cutout)

# Now cut the horizontal section to the correct height (horiz_height)
# Remove the lower part of the horizontal bar so only horiz_height thickness remains at the top
horiz_cut_z = col_height + horiz_height
excess_horiz_cut = (
    cq.Workplane("XY")
    .transformed(offset=(col_length, 0, col_height))
    .box(horiz_length, col_width - 1e-6, col_height, centered=(False, True, False))
)

result = u_shape.cut(excess_horiz_cut)

result.val().exportStl("MCTS_with_Const.stl")
