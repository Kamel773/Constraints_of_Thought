import cadquery as cq

# Dimensions
dim_x = 0.990099  # block length
dim_y = 0.415842  # block width
block_height = 0.990099
hole_dia = 0.471867
pipe_outer_dia = 0.517113
pipe_height = 0.334158

# Translation vector
tx, ty, tz = 0, -0.207921, 0.025308

# Start a new workplane
result = (
    cq.Workplane("XY")
    # Create the base block
    .box(dim_x, dim_y, block_height, centered=(True, True, False))
    # Cut the hole
    .faces(">Z").workplane(centerOption="CenterOfBoundBox")
    .hole(hole_dia)
    # Create the pipe: annulus on top face
    .faces(">Z").workplane(centerOption="CenterOfBoundBox")
    .center(0, 0)
    .circle(pipe_outer_dia/2).circle(hole_dia/2)
    .extrude(pipe_height)
    # Apply translation
    .translate((tx, ty, tz))
)

# Export to STL
result.val().exportStl("ToT.stl")