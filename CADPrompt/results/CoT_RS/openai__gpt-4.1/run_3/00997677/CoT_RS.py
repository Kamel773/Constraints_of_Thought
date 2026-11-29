import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Start with base rectangle
base = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Positions for the two columns (symmetrical at each end along X)
col_y = 0  # Centered along Y
x_offset = (base_length / 2) - margin - (col_length / 2)

# Column 1 position
col1 = (
    cq.Workplane('XY')
    .center(-x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Column 2 position
col2 = (
    cq.Workplane('XY')
    .center(x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine all parts
assembly = base.union(col1).union(col2)

# Translate the assembly so that the base of the columns aligns with the bottom of the base rectangle
# Originally, columns start on Z=0; base is from Z=0 to Z=base_thickness,
# so columns need to be shifted down by base_thickness
assembly = assembly.translate((0, 0, -base_thickness))

# Export to STL
assembly.val().exportStl("CoT_RS.stl")
