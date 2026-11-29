import cadquery as cq

# Parameters
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
hole_diameter = 0.471867
pipe_outer_diameter = 0.517113
pipe_height = 0.334158
# Assembly translation
trans_x = 0
trans_y = -0.207921
trans_z = 0.025308

# 1. Create block
result = (
    cq.Workplane('XY')
    .rect(block_length, block_width)
    .extrude(block_height)
)

# 2. Cut central hole in the block's top face
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .hole(hole_diameter)
)

# 3. Create the pipe (annulus) on top of the block
# We sketch the annulus on the top face and extrude
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .circle(pipe_outer_diameter / 2)
    .circle(hole_diameter / 2)
    .extrude(pipe_height)
)

# 4. Translate the entire assembly
result = result.translate((trans_x, trans_y, trans_z))

# Export as STL
result.val().exportStl("MCTS.stl")