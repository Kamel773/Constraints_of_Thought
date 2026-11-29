import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.75
base_height = 0.00195
small_length = 0.281257
small_width = 0.0625

# Create the larger rectangular solid
base = cq.Workplane('XY').box(base_length, base_width, base_height)

# Calculate the placement for the smaller rectangle
# Left edge of small rectangle aligns with right edge of base rectangle
# Its bottom edge is centered vertically on the base's height
x_pos = base_length / 2 + small_length / 2
z_pos = 0  # Same height as base
# Center small rectangle vertically on right edge of base
# So y = 0 (centered), but offset by (base_width/2 - small_width/2) to center vertically
# However, 'centered vertically' here means along the Y axis, so center at y=0

y_pos = 0

# Create the small rectangle and position it
small = (
    cq.Workplane('XY')
    .box(small_length, small_width, base_height)
    .translate((x_pos, y_pos, 0))
)

# Combine the two solids
result = base.union(small)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")