import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Start by making the base rectangle on the XY plane at z=0
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Calculate the column center positions along X
col_x_offset = (base_length / 2) - (col_length / 2) - margin
col_y_pos = 0  # Centered along Y

# Create the two columns
col1 = (
    cq.Workplane("XY")
    .center(-col_x_offset, col_y_pos)
    .rect(col_length, col_width)
    .extrude(col_height)
)
col2 = (
    cq.Workplane("XY")
    .center(col_x_offset, col_y_pos)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine all parts
assembly = base.union(col1).union(col2)

# The columns start at z=0, base sits at z=0..base_thickness,
# so the 'bottom' is at z=0 (columns), and the base is above.
# To make the base of the columns flush with the bottom of the base,
# move the whole assembly down by base_thickness (so the columns' base is at z=0)
assembly = assembly.translate((0, 0, -base_thickness))

# Export as STL
assembly.val().exportStl("ToT.stl")