import cadquery as cq

# Dimensions
dim_block_length = 0.990099
dim_block_width = 0.415842
dim_block_height = 0.990099
dim_hole_dia = 0.471867
dim_pipe_outer_dia = 0.517113
dim_pipe_inner_dia = dim_hole_dia
dim_pipe_height = 0.334158
# Translation vector
trans_x, trans_y, trans_z = 0, -0.207921, 0.025308

# 1. Create the base square block, centered on XY
block = (
    cq.Workplane('XY')
    .box(dim_block_length, dim_block_width, dim_block_height, centered=(True, True, False))
)

# 2. Cut the hole (cylinder) through the center of the top face
block_with_hole = (
    block.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(dim_hole_dia)
)

# 3. Create the annulus (pipe) on top face
pipe = (
    block_with_hole.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .circle(dim_pipe_outer_dia/2)
    .circle(dim_pipe_inner_dia/2)
    .extrude(dim_pipe_height)
)

# 4. Translate the entire assembly
final = pipe.translate((trans_x, trans_y, trans_z))

# 5. Export as STL
final.val().exportStl('CoT_RS.stl')
