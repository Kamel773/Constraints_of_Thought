import cadquery as cq

# Base rectangle dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

# Column rectangle dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Calculate positions for columns (symmetrical at each end)
col_x_offset = (base_length / 2) - (col_length / 2) - margin
col_y = 0  # Centered along Y

# Create the base
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_thickness)

# First column (positive X)
col1 = (
    cq.Workplane("XY")
    .center(col_x_offset, 0)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Second column (negative X)
col2 = (
    cq.Workplane("XY")
    .center(-col_x_offset, 0)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine base and columns
assembly = base.union(col1).union(col2)

# Translate assembly so that the base of the columns aligns with the bottom of the base
assembly = assembly.translate((0, 0, -base_thickness))

assembly.val().exportStl("MCTS_with_CoT.stl")