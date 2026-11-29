import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Create the base
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_thickness)

# Positions for columns (symmetrical along the length)
col_y = 0  # Centered along width
col_x_offset = (base_length/2 - margin - col_length/2)

# First column (at one end)
col1 = (
    cq.Workplane("XY")
    .center(-col_x_offset, 0)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Second column (at the other end)
col2 = (
    cq.Workplane("XY")
    .center(col_x_offset, 0)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine base and columns
assembly = base.union(col1).union(col2)

# Move the assembly so the base of the columns aligns with the bottom of the base
# The columns are extruded upwards from Z=0, and the base is above Z=0, so shift down by base_thickness
assembly = assembly.translate((0, 0, -base_thickness))

# Export to STL
assembly.val().exportStl("ToT.stl")