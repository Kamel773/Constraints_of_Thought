import cadquery as cq
length = 0.990099
width = 0.415842
height = 0.990099
d_hole = 0.471867
outer_d = 0.517113
pipe_height = 0.334158
dx = 0
dy = -0.207921
dz = 0.025308
# Create the base block
base = cq.Workplane("XY").box(length, width, height)
# Drill the hole through the center of the top face
top_face = base.faces(">Z")
hole_block = top_face.workplane().hole(d_hole)
# Create the hollow pipe (annulus) on top of the block
pipe = hole_block.faces(">Z").workplane().circle(outer_d/2).circle(d_hole/2).extrude(pipe_height)
# Translate the finished part
result = pipe.translate((dx, dy, dz))
result.val().exportStl("MCTS_with_Const.stl")