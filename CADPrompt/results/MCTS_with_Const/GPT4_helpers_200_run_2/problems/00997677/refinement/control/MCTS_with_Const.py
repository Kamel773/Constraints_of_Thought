import cadquery as cq

base_length = 1.5
base_width = 0.75
base_thickness = 0.034954
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Create the base
result = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)

# Calculate X position for the columns (symmetrical about center, margin from edge)
x_offset = (base_length / 2) - (margin + col_length / 2)
y_offset = 0
z_base = base_thickness

# First column at negative X
col1 = (
    cq.Workplane('XY')
    .workplane(offset=z_base)
    .center(-x_offset, y_offset)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Second column at positive X
col2 = (
    cq.Workplane('XY')
    .workplane(offset=z_base)
    .center(x_offset, y_offset)
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Combine base and columns
result = result.union(col1).union(col2)

# Translate down so the bottom of the columns is at Z=0
result = result.translate((0, 0, -base_thickness))

result.val().exportStl("MCTS_with_Const.stl")
