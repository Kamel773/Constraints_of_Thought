import cadquery as cq

# Parameters
dx = 0.990099  # block length
dy = 0.415842  # block width
h_block = 0.990099  # block height
d_hole = 0.471867  # hole diameter
d_pipe_outer = 0.517113  # pipe outer diameter
h_pipe = 0.334158  # pipe height

# Create the base block
block = cq.Workplane("XY").box(dx, dy, h_block, centered=(True, True, False))

# Create the hole on the top surface
pipe_hole = (
    block.faces(">Z")
    .workplane(centerOption='CenterOfBoundBox')
    .circle(d_hole / 2)
    .cutThruAll()
)

# Create the pipe (annular extrusion)
pipe = (
    pipe_hole.faces(">Z")
    .workplane(centerOption='CenterOfBoundBox')
    .circle(d_pipe_outer / 2)
    .circle(d_hole / 2)
    .extrude(h_pipe)
)

# Final translation
final = pipe.translate((0, -0.207921, 0.025308))

# Export
final.val().exportStl("ToT.stl")