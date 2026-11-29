import cadquery as cq

# Step 1: Create the square block base
dim_length = 0.990099
width = 0.415842
height = 0.990099

block = (
    cq.Workplane("XY")
    .rect(dim_length, width)
    .extrude(height)
)

# Step 2: Center of the top face will be used for further features
# Step 3: Sketch a circle on the top face for the through-hole
dia_hole = 0.471867

# Step 4: Cut the through-hole by extruding the circle downward
block = (
    block
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(dia_hole, height)
)

# Step 5: Sketch an annulus (pipe outline) on the same top face
pipe_inner_dia = 0.471867
pipe_outer_dia = 0.517113
pipe_height = 0.334158

pipe = (
    cq.Workplane("XY")
    .workplane(offset=height)
    .center(0, 0)
    .circle(pipe_outer_dia / 2)
    .circle(pipe_inner_dia / 2)
    .extrude(pipe_height)
)

# Step 6: Combine the block and the pipe
assembly = block.union(pipe)

# Step 7: Translate the assembly as specified
final = assembly.translate((0, -0.207921, 0.025308))

# Export the final solid
final.val().exportStl("Const.stl")