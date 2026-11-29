import cadquery as cq
# Block dimensions
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
# Hole and pipe dimensions
d_hole = 0.471867
pipe_outer_d = 0.517113
pipe_height = 0.334158
# Translation vector
trans_vec = (0, -0.207921, 0.025308)
# Create the base block (centered on XY)
result = (
    cq.Workplane('XY')
    .rect(block_length, block_width)
    .extrude(block_height)
)
# Cut the through hole from the top face (centered)
result = (
    result
    .faces('+Z')
    .workplane(centerOption='CenterOfBoundBox')
    .circle(d_hole / 2)
    .cutThruAll()
)
# Sketch annulus for the hollow pipe and extrude up
result = (
    result
    .faces('+Z')
    .workplane(centerOption='CenterOfBoundBox')
    .circle(pipe_outer_d / 2)
    .circle(d_hole / 2)
    .extrude(pipe_height)
)
# Translate the final solid as specified
result = result.translate(trans_vec)
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
