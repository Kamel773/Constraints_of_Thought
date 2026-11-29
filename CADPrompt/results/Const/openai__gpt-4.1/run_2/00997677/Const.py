import cadquery as cq

# Parameters
base_length = 1.5
base_width = 0.75
base_height = 0.034954

col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
col_offset = 0.055864

# Draw base rectangle and extrude
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Calculate positions for columns (centered along Y, offset along X)
col1_x = -0.5 * base_length + col_offset + 0.5 * col_length
col2_x = 0.5 * base_length - col_offset - 0.5 * col_length
col_y = 0  # centered along Y
col_z = base_height  # to place columns on top of the base

# Create first column
col1 = (
    cq.Workplane("XY")
    .center(col1_x, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Create second column
col2 = (
    cq.Workplane("XY")
    .center(col2_x, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine base and columns
assembly = base.union(col1.translate((0, 0, base_height)))\
                .union(col2.translate((0, 0, base_height)))

# Calculate translation needed: align bottom of columns with bottom of base
# After union, the bottom is at z=0, but columns start at z=base_height. Need to move down by col_height
final = assembly.translate((0, 0, -col_height))

# Export STL
final.val().exportStl("Const.stl")