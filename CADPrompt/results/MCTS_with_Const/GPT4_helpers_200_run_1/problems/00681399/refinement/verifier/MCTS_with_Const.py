import cadquery as cq
# Dimensions
length = 0.990099
width = 0.415842
height = 0.990099
hole_d = 0.471867
pipe_outer_d = 0.517113
pipe_height = 0.334158
# Translation
trans = (0, -0.207921, 0.025308)
# Create square block
block = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))
# Put through hole (from top face through block)
block = block.faces("+Z").workplane(centerOption="CenterOfBoundBox").hole(hole_d, height)
# On the same top face, create annulus for pipe
pipe = (
    cq.Workplane("XY")
    .workplane(offset=height)
    .center(0,0)
    .circle(pipe_outer_d/2)
    .circle(hole_d/2)
    .extrude(pipe_height)
)
# Union pipe with block
assembly = block.union(pipe)
# Translate assembly
result = assembly.translate(trans)
# Export
result.val().exportStl("MCTS_with_Const.stl")
