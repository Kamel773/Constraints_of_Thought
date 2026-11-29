import cadquery as cq

base_length = 0.9375
base_width = 1.5
base_height = 0.375

l_arm1_length = 0.234375
l_arm1_height = 0.328125
l_arm2_length = base_length
l_thickness = 0.234375
l_extrude_height = 0.328125

# Create base block centered at origin
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# L-shape profile: arms along +X and +Y, inner corner at (0,0)
l_shape = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(l_arm2_length, 0)
    .lineTo(l_arm2_length, l_thickness)
    .lineTo(l_thickness, l_thickness)
    .lineTo(l_thickness, l_arm1_height)
    .lineTo(0, l_arm1_height)
    .close()
)

# Place L-shape on the top face, aligned with (-base_length/2, -base_width/2, +base_height/2)
l_origin_x = -base_length/2
l_origin_y = -base_width/2
l_origin_z = base_height/2

l_feature = (
    l_shape
    .translate((l_origin_x, l_origin_y, l_origin_z))
    .extrude(l_extrude_height)
)

# Combine base and L-feature
result = result.union(l_feature)

# Center the whole structure in Z by shifting up by base_height/2
result = result.translate((0, 0, base_height/2))

result.val().exportStl("MCTS_with_Const.stl")
