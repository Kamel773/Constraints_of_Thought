import cadquery as cq

# Parameters
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
hole_diameter = 0.471867
pipe_outer_diameter = 0.517113
pipe_height = 0.334158
translation_vector = (0, -0.207921, 0.025308)

# 1. Create square sketch and extrude to form block
result = (
    cq.Workplane('XY')
    .box(block_length, block_width, block_height, centered=(True, True, False))
)

# 2. Cut central hole from top face
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .circle(hole_diameter/2)
    .cutBlind(-block_height)
)

# 3. Add hollow pipe (annulus) on top face
pipe = (
    cq.Workplane('XY')
    .workplane(offset=block_height)
    .center(0, 0)
    .circle(pipe_outer_diameter/2)
    .circle(hole_diameter/2)
    .extrude(pipe_height)
)

# 4. Combine block and pipe
result = result.union(pipe)

# 5. Apply translation
result = result.translate(translation_vector)

# 6. Export
result.val().exportStl("MCTS_with_CoT.stl")