import cadquery as cq
# Start a new part: create the rectangular base (block)
length = 0.990099
width = 0.415842
height = 0.990099
base = cq.Workplane("XY").box(length, width, height)
# Verify top face dimensions (they are given by the box parameters)
# Create a circular hole through the center of the top face
d_hole = 0.471867
hole = base.faces(">Z").workplane().hole(d_hole)
# Create the annulus (pipe wall) on the same face
d_inner = d_hole
outer_d = 0.517113
pipe_height = 0.334158
annulus = hole.faces(">Z").workplane().center(0,0).circle(outer_d/2).circle(d_inner/2).extrude(pipe_height)
# Final assembly is the block with a hole and the hollow pipe
result = annulus
# Translate the result as specified
dx = 0
dy = -0.207921
dz = 0.025308
result = result.translate((dx, dy, dz))
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")