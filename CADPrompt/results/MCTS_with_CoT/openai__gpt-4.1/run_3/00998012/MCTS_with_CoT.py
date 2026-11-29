import cadquery as cq

# Dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375
l_arm1_length = 0.234375  # shorter arm (width)
l_arm1_height = 0.328125  # shorter arm (height)
l_arm2_length = base_length  # longer arm runs along base length
l_thickness = l_arm1_length  # L arms are both this thick
l_height = 0.328125

# Create base block centered on XY
result = cq.Workplane('XY').box(base_length, base_width, base_height)

# The top face is at Z = base_height/2
# L-shape will be positioned to align with one corner (let's use the lower left corner: -base_length/2, -base_width/2)
# Construct the L-shape as a 2D profile on the top face, then extrude
# L-shape starts at (base_lower_left_x, base_lower_left_y)
l_base_x = -base_length/2
l_base_y = -base_width/2

# Define L-shape profile as a wire
l_points = [
    (l_base_x, l_base_y),
    (l_base_x + l_arm1_length, l_base_y),
    (l_base_x + l_arm1_length, l_base_y + l_height),
    (l_base_x + l_arm2_length, l_base_y + l_height),
    (l_base_x + l_arm2_length, l_base_y + l_height - l_arm1_length),
    (l_base_x + l_arm1_length, l_base_y + l_height - l_arm1_length),
    (l_base_x + l_arm1_length, l_base_y),
    (l_base_x, l_base_y)
]

# Make L-shaped block on top
result = result.faces('>Z').workplane().polyline(l_points).close().extrude(l_height)

# Center vertically by translating by +base_height/2
result = result.translate((0, 0, base_height/2))

result.val().exportStl("MCTS_with_CoT.stl")