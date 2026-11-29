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

# Create the base
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_thickness)

# Compute X positions for the two columns (at each end, symmetric)
col_x_offset = (base_length / 2) - margin - (col_length / 2)

# Both columns are centered in Y
col_y = 0

# Place and extrude the columns ON TOP of the base
columns = (
    cq.Workplane("XY")
    .center(-col_x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
    .union(
        cq.Workplane("XY")
        .center(col_x_offset, col_y)
        .rect(col_length, col_width)
        .extrude(col_height)
    )
)

# Move columns UP so their base sits on top of the base
columns = columns.translate((0, 0, base_thickness))

# Combine base and columns
assembly = base.union(columns)

# Translate assembly so base of columns aligns with bottom of base rectangle
assembly = assembly.translate((0, 0, -base_thickness))

result = assembly
result.val().exportStl("MCTS_with_Const.stl")
