import cadquery as cq

# Step 1: Define dimensions for the frame
outer_length = 1.5
outer_width = 1.5
inside_padding = 0.17649
extrusion_height = 0.00265

# Step 2: Calculate inner dimensions
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding

# Step 3: Create outer and inner squares (centered at origin) and extrude them to solids
# Outer square solid
outer_square = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width, centered=True)
    .extrude(extrusion_height)
)
# Inner square solid
inner_square = (
    cq.Workplane("XY")
    .rect(inner_length, inner_width, centered=True)
    .extrude(extrusion_height)
)

# Step 4: Subtract inner solid from outer solid to make the frame
frame = outer_square.cut(inner_square)

# Export as STL
frame.val().exportStl("Const.stl")