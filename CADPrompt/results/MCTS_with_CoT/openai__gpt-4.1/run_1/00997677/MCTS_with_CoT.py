import cadquery as cq

# Base dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954

# Column dimensions
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Create base
result = cq.Workplane("XY").rect(base_length, base_width).extrude(base_thickness)

# Y position for columns: centered along width
col_y = 0

# X positions for columns (symmetrical at each end, inside the margin)
col_x1 = -base_length/2 + margin + col_length/2
col_x2 = base_length/2 - margin - col_length/2

# Z position for columns (initially placed on top of base, then will translate entire assembly)
col_z = base_thickness

# Add first column
result = result.union(
    cq.Workplane("XY")
    .center(col_x1, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
    .translate((0, 0, col_z))
)

# Add second column
result = result.union(
    cq.Workplane("XY")
    .center(col_x2, col_y)
    .rect(col_length, col_width)
    .extrude(col_height)
    .translate((0, 0, col_z))
)

# Translate so the bottom of the columns aligns with the bottom of the base
result = result.translate((0, 0, -col_height))

result.val().exportStl("MCTS_with_CoT.stl")