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

# Create base
base = (
    cq.Workplane('XY')
    .rect(base_length, base_width)
    .extrude(base_thickness)
)

# Calculate positions for columns (symmetrically at each end, with margin)
col_x_offset = (base_length / 2) - (col_length / 2) - margin
col_y = 0  # Centered along Y

# Create first column
col1 = (
    cq.Workplane('XY')
      .center(+col_x_offset, col_y)
      .rect(col_length, col_width)
      .extrude(col_height)
)

# Create second column
col2 = (
    cq.Workplane('XY')
      .center(-col_x_offset, col_y)
      .rect(col_length, col_width)
      .extrude(col_height)
)

# Combine all solids
assembly = base.union(col1).union(col2)

# Translate so that the base of the columns aligns with the bottom of the base rectangle
# Columns start at Z=0, base is above at base_thickness; move entire object down by base_thickness
assembly = assembly.translate((0, 0, -base_thickness))

# Export to STL
assembly.val().exportStl("CoT_RS.stl")
