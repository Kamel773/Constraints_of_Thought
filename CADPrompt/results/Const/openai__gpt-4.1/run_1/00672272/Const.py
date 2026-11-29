import cadquery as cq

# Define main body dimensions
length = 0.647727
width = 0.051136
base_height = 0.025568

# Define tab (square) dimensions
square_length = length / 16  # 0.040483
square_width = width         # 0.051136
square_height = base_height / 3  # 0.008523

# Create the main rectangular body
base = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(base_height)
)

# Positions for the two tabs (centered on short edges)
y_center = 0  # Centered in Y (width axis)
# X positions are at +-half the length, since the tabs are centered on the short edges
x1 = -length / 2 + square_length / 2  # First short edge
x2 =  length / 2 - square_length / 2  # Opposite short edge
z_base = base_height  # Place tabs on top of base

tab1 = (
    cq.Workplane('XY')
    .transformed(offset=(x1, y_center, z_base))
    .rect(square_length, square_width)
    .extrude(square_height)
)

tab2 = (
    cq.Workplane('XY')
    .transformed(offset=(x2, y_center, z_base))
    .rect(square_length, square_width)
    .extrude(square_height)
)

# Combine base and tabs
result = base.union(tab1).union(tab2)

# Export as STL
result.val().exportStl("Const.stl")