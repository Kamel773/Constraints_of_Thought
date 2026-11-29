import cadquery as cq

# Parameters
block_length = 0.990099
block_width = 0.415842
block_height = 0.990099
hole_diameter = 0.471867
pipe_inner_diameter = 0.471867
pipe_outer_diameter = 0.517113
pipe_height = 0.334158
translation_vec = (0, -0.207921, 0.025308)

# Step 1: Create the square block base
block = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Step 2: Locate the center of the top face (needed for next sketches)
top_face = block.faces("+Z")

# Step 3 & 4: Sketch a circle at the center of the top face and cut the hole through the block
block_with_hole = (
    top_face.workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter, block_height)
)

# Step 5: Sketch an annulus (pipe wall) on the top face (concentric with the hole)
annulus = (
    block_with_hole.faces("+Z").workplane(centerOption="CenterOfBoundBox")
    .circle(pipe_outer_diameter / 2)
    .circle(pipe_inner_diameter / 2)
    .extrude(pipe_height)
)

# Step 6: Combine block with hollow pipe
assembly = block_with_hole.union(annulus)

# Step 7: Translate the entire assembly as specified
assembly = assembly.translate(translation_vec)

# Export to STL
assembly.val().exportStl("Const.stl")