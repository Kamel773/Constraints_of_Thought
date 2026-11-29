import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
col_margin = 0.055864

# Create base rectangle
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_thickness)

# Compute Y offset for columns (symmetrical placement at each end)
col_y = 0  # columns are centered along width

# Compute X offsets for columns
col_x_offset = (base_length / 2) - (col_length / 2) - col_margin

# Left column position
left_col_center = (-col_x_offset, col_y)
# Right column position
right_col_center = (col_x_offset, col_y)

# Create one column at left end
left_col = (cq.Workplane("XY")
    .center(*left_col_center)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Create one column at right end
right_col = (cq.Workplane("XY")
    .center(*right_col_center)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine all parts
assembly = base.union(left_col).union(right_col)

# Compute translation to align base of columns with bottom of base rectangle
# Columns start at z=0, base sits on z=0 to z=base_thickness
# To bring base of columns to base's bottom, shift assembly down by base_thickness
assembly = assembly.translate((0, 0, -base_thickness))

# Export as STL
assembly.val().exportStl("CoT.stl")
