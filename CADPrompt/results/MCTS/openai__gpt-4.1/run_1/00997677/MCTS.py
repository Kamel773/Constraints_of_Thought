import cadquery as cq

# Base dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

# Column dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
col_margin = 0.055864

# Start with the base
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Calculate X positions for the two columns (left and right)
col_x_offset = (base_length / 2) - (col_margin + (col_length / 2))
col_y_center = 0  # Centered along Y

# The columns should be placed symmetrically at each end (in X)
col_positions = [(-col_x_offset, col_y_center), (col_x_offset, col_y_center)]

# Start from the top of the base
wp_cols = base.faces("+Z")

for x, y in col_positions:
    wp_cols = (
        wp_cols
        .workplane(centerOption="CenterOfMass")
        .transformed(offset=(x, y, 0))
        .rect(col_length, col_width)
        .extrude(col_height)
    )

# The columns are extruded upwards from the top of the base,
# so the total height from the XY plane to the top of the columns is base_thickness + col_height.
# We want the BOTTOM of the columns to be flush with the bottom of the base (i.e., Z=0).
# So translate the whole assembly down by base_thickness along Z.
final = wp_cols.translate((0, 0, -base_thickness))

# Export as STL
final.val().exportStl("MCTS.stl")