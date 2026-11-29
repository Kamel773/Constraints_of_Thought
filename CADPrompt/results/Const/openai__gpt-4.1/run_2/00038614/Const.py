import cadquery as cq

# Step 1: Define the outer square dimensions
outer_length = 1.5
outer_width = 1.5

# Step 2: Define the inside padding and calculate the inner square dimensions
inside_padding = 0.17649
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding

# Step 3: Create the outer square profile (centered at the origin) as a face
gap_height = 0.00265  # Use final height for extrusion
# Make a frame by creating the outer rectangle, then cut out the inner rectangle as a hole
frame = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width, centered=True)
    .rect(inner_length, inner_width, centered=True)
    .extrude(gap_height)
)

# Export the result as STL
frame.val().exportStl("Const.stl")