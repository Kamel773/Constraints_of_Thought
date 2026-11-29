import cadquery as cq
# Base rectangle dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954
# Column (leg) dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
# Margin from end
margin = 0.055864
# Create base
wp = cq.Workplane('XY')
base = wp.rect(base_length, base_width).extrude(base_thickness)
# Y positions: columns are centered on Y axis (width)
col_y = 0
# X positions: symmetric at each end with margin
col_x_offset = base_length / 2 - margin - col_length / 2
# First column (positive X)
col1 = (
    cq.Workplane('XY')
    .center(col_x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)
# Second column (negative X)
col2 = (
    cq.Workplane('XY')
    .center(-col_x_offset, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
)
# Union columns to base
assembly = base.union(col1).union(col2)
# Translate down so column bottoms align with base bottom
assembly = assembly.translate((0, 0, -col_height))
result = assembly
result.val().exportStl("MCTS_with_Const.stl")