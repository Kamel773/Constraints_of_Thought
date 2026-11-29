import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
col_margin = 0.055864

# Start with the base rectangle
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Calculate Y position for columns (centered on width)
col_y = 0

# X positions for columns (symmetrically at each end, with margin)
col_x_offset = (base_length / 2) - (col_length / 2) - col_margin
col1_x = -col_x_offset
col2_x = col_x_offset

# Create the first column
col1 = (
    cq.Workplane("XY")
    .center(col1_x, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Create the second column
col2 = (
    cq.Workplane("XY")
    .center(col2_x, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine all parts
assembly = base.union(col1).union(col2)

# Translate so that the base of the columns aligns with the bottom of the base rectangle
# The columns start at z=0, base is at z=0, but columns should align so their bottom is flush with the base's bottom,
# so we need to translate everything down by col_height (so the bottom of the columns is at z=0)
result = assembly.translate((0, 0, -col_height))

# Export to STL
result.val().exportStl("CoT.stl")