import cadquery as cq

# Base rectangle dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

# Column dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
col_margin = 0.055864

# Start by creating the base
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Calculate X position for columns (symmetrical placement at each end)
x_offset = (base_length / 2) - (col_margin + (col_length / 2))
# Columns are centered in Y

y_offset = 0

# Create one column at +x, and one at -x
col1 = (
    cq.Workplane("XY")
    .center(x_offset, y_offset)
    .rect(col_length, col_width)
    .extrude(col_height)
)
col2 = (
    cq.Workplane("XY")
    .center(-x_offset, y_offset)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine all parts
assembly = base.union(col1).union(col2)

# Translate the whole assembly so the base of the columns aligns with the bottom of the base
# The columns currently start at Z=base_thickness; we want their base at Z=0
assembly = assembly.translate((0, 0, -base_thickness))

# Export to STL
assembly.val().exportStl("ToT.stl")