import cadquery as cq

# Parameters
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
hole_diameter = 0.471867
pipe_outer_diameter = 0.517113
pipe_height = 0.334158
translation_vec = (0, -0.207921, 0.025308)

# 1. Create square block base
result = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# 2. Cut hole through the block (centered on top face)
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# 3. Create the hollow pipe (annulus) on top face, concentric with hole
pipe = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(pipe_outer_diameter / 2)
    .circle(hole_diameter / 2)
    .extrude(pipe_height)
)

# Position the pipe on top of the block
pipe = pipe.translate((0, 0, block_height))

# Combine block and pipe
assembly = result.union(pipe)

# Final translation
assembly = assembly.translate(translation_vec)

# Export to STL
assembly.val().exportStl("MCTS.stl")