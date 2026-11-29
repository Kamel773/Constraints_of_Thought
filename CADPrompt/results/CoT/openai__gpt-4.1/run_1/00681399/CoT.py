import cadquery as cq

# Dimensions
dim_block_x = 0.990099

dim_block_y = 0.415842

dim_block_z = 0.990099

hole_diameter = 0.471867

annulus_inner_d = hole_diameter
annulus_outer_d = 0.517113

pipe_height = 0.334158

# Build block
pipe = (
    cq.Workplane('XY')
    .box(dim_block_x, dim_block_y, dim_block_z, centered=(True, True, False))
    # Cut circular hole through top face
    .faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .hole(hole_diameter)
    # Make annulus sketch
    .faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .circle(annulus_outer_d/2)
    .circle(annulus_inner_d/2)
    .extrude(pipe_height)
    # Translate for centering and raising
    .translate((0, -0.207921, 0.025308))
)

pipe.val().exportStl('CoT.stl')