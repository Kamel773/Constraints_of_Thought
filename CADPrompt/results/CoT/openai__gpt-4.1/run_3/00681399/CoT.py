import cadquery as cq

# Parameters
dim_x = 0.990099   # Length of square block
_dim_y = 0.415842  # Width of square block
height = 0.990099  # Height of square block
hole_dia = 0.471867  # Diameter of pipe hole (and inner pipe)
pipe_outer_dia = 0.517113  # Outer diameter of pipe
pipe_height = 0.334158  # Height of pipe
translate_vec = (0, -0.207921, 0.025308)  # Final translation

# 1. Create the square block, centered at origin
block = (
    cq.Workplane("XY")
    .box(dim_x, _dim_y, height, centered=(True, True, False))
)

# 2. Cut the hole on the top face
hole = (
    block.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_dia)
)

# 3. Create the pipe (annulus) on the same top face
pipe = (
    hole.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(pipe_outer_dia/2)
    .circle(hole_dia/2)
    .extrude(pipe_height)
)

# 4. Final translation to center and raise assembly
result = pipe.translate(translate_vec)

# 5. Save as STL
result.val().exportStl("CoT.stl")
