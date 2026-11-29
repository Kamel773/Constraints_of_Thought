import cadquery as cq

# Base rectangle dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

# Column dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Compute Y positions for the two columns (at each end, symmetric)
col_y = 0  # Centered in Y
# X positions
col_x_offset = (base_length / 2) - margin - (col_length / 2)

# Start by creating the base
result = cq.Workplane("XY").rect(base_length, base_width).extrude(base_thickness)

# Add left column
result = result.union(
    cq.Workplane("XY")
    .center(-col_x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Add right column
result = result.union(
    cq.Workplane("XY")
    .center(col_x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Translate assembly so the base of the columns aligns with the bottom of the base
result = result.translate((0, 0, -base_thickness))

result.val().exportStl("MCTS_with_Const.stl")