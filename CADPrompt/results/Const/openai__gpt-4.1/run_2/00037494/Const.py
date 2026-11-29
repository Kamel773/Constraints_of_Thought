import cadquery as cq

# Parameters
outer_width = 0.23077
outer_height = 0.23077
extrude_length = 0.75
inside_padding = 0.023077
inner_width = outer_width - 2 * inside_padding  # 0.18462
inner_height = outer_height - 2 * inside_padding  # 0.18462

# Step 1: Sketch outer square profile in XZ plane (centered at origin)
outer_square = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(outer_width, outer_height)
)

# Step 2: Extrude outer square along Y-axis
outer_extrusion = outer_square.extrude(extrude_length)

# Step 3: Sketch inner square (centered, same XZ plane)
inner_square = (
    cq.Workplane("XZ")
    .center(0, 0)
    .rect(inner_width, inner_height)
)

# Step 4: Extrude inner square negatively along Y-axis
# To ensure the subtraction works properly, we position this extrusion to match the outer one
inner_extrusion = inner_square.extrude(-extrude_length)

# Step 5: Subtract inner_extrusion from outer_extrusion to create the hollow pipe
pipe = outer_extrusion.cut(inner_extrusion)

# Export the result
pipe.val().exportStl("Const.stl")