import cadquery as cq

# Dimensions
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
hole_diameter = 0.471867
pipe_outer_diameter = 0.517113
pipe_height = 0.334158

# 1. Create the square block
block = (
    cq.Workplane("XY")
    .box(block_length, block_width, block_height, centered=(True, True, False))
)

# 2. Cut the circular hole in the center of the top face
block_with_hole = (
    block.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# 3. Sketch an annulus (circle with a concentric hole) on the top face
pipe = (
    block_with_hole.faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .center(0,0)
    .circle(pipe_outer_diameter/2)
    .circle(hole_diameter/2)
    .extrude(pipe_height)
)

# 4. Translate the assembly
final = pipe.translate((0, -0.207921, 0.025308))

# 5. Export to STL
final.val().exportStl("CoT.stl")
