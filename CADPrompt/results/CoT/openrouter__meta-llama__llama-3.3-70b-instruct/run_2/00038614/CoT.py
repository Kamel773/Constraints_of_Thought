from cadquery import cq

# Define the outer dimensions and padding
outer_length = 1.5
outer_width = 1.5
inside_padding = 0.17649
extrusion_height = 0.00265

# Calculate the inner dimensions
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding

# Create the outer frame
outer_frame = (cq.Workplane("XY")
               .rect(outer_length, outer_width)
               .extrude(extrusion_height))

# Create the inner frame
inner_frame = (cq.Workplane("XY")
               .rect(inner_length, inner_width)
               .extrude(extrusion_height))

# Subtract the inner frame from the outer frame to create the square-shaped frame
frame = outer_frame - inner_frame

# Save the frame as an STL file
frame.val().exportStl("CoT.stl")