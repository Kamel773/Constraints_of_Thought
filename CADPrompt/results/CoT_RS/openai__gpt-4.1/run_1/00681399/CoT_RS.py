import cadquery as cq

# Parameters
dim_length = 0.990099
width = 0.415842
height = 0.990099
hole_dia = 0.471867
pipe_outer_dia = 0.517113
pipe_inner_dia = hole_dia
pipe_height = 0.334158
translate_vec = (0, -0.207921, 0.025308)

# Step 1: Create the square block
block = (
    cq.Workplane("XY")
    .rect(dim_length, width)
    .extrude(height)
)

# Step 2: Cut the circular hole through the top center of the block
block_with_hole = (
    block.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_dia)
)

# Step 3: Sketch the annulus and extrude it to form the pipe
pipe = (
    block_with_hole.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(pipe_outer_dia / 2)
    .circle(pipe_inner_dia / 2)
    .extrude(pipe_height)
)

# Step 4: Translate the assembly as specified
final_part = (
    pipe.translate(translate_vec)
)

# Export as STL
final_part.val().exportStl("CoT_RS.stl")