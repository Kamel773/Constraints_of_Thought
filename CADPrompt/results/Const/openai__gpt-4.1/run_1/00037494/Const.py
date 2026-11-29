import cadquery as cq

# Parameters
outer_width = 0.23077
outer_height = 0.23077
extrude_length = 0.75
inside_padding = 0.023077
inner_width = outer_width - 2 * inside_padding  # 0.18462
inner_height = outer_height - 2 * inside_padding  # 0.18462

# Step 1: Create the outer square profile in the XZ plane, centered at origin
outer_pipe = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(outer_width, outer_height)
    .extrude(extrude_length)
)

# Step 3: Create the inner (hollow) square profile, centered at origin, same XZ plane
# Step 4: Cut the inner square by extruding negatively along the Y-axis
pipe_with_hole = (
    outer_pipe.faces("<Y")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .rect(inner_width, inner_height)
    .cutBlind(-extrude_length)
)

# Export the result as STL
pipe_with_hole.val().exportStl("Const.stl")