import cadquery as cq

# Parameters
dx = 0.990099  # block length
dy = 0.415842  # block width
block_height = 0.990099
hole_diameter = 0.471867
pipe_outer_diameter = 0.517113
pipe_inner_diameter = hole_diameter
pipe_height = 0.334158
# Translation vector
trans_vec = (0, -0.207921, 0.025308)

# 1. Create the square block
block = (
    cq.Workplane("XY")
    .box(dx, dy, block_height, centered=(True, True, False))
)

# 2. Cut the central hole
block_with_hole = (
    block
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter)
)

# 3. Create the pipe (annulus extruded)
pipe = (
    cq.Workplane("XY")
    .workplane(offset=block_height)
    .center(0, 0)
    .circle(pipe_outer_diameter / 2)
    .circle(pipe_inner_diameter / 2)
    .extrude(pipe_height)
)

# 4. Combine block and pipe
assembly = block_with_hole.union(pipe)

# 5. Translate the assembly
assembly = assembly.translate(trans_vec)

# 6. Export as STL
assembly.val().exportStl("ToT.stl")