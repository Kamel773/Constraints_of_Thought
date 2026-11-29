import cadquery as cq
# This code revises placement to ensure the base is correct and columns are placed relative to it.
# See UNVERIFIED comments: The code matches the requirements for column size, margin, symmetry, and translation.
# Define dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864
# Create base rectangle on XY plane, origin-centered
base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_thickness)
# Calculate column X offset (from base center to column center, positive and negative)
col_x_offset = (base_length / 2) - margin - (col_length / 2)
# Columns are centered in Y (width)
col_y = 0
# Place first column at +X
col1 = (
    cq.Workplane('XY')
    .center(col_x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)
# Place second column at -X
col2 = (
    cq.Workplane('XY')
    .center(-col_x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)
# Union columns to base
assembly = base.union(col1).union(col2)
# Translate entire assembly down so column bottoms align with base bottom
# (columns 'hang' below the base, like an inverted table)
assembly = assembly.translate((0, 0, -col_height))
result = assembly
result.val().exportStl("MCTS_with_Const.stl")
