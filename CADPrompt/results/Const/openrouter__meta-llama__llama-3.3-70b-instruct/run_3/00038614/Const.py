from cadquery import cq

# Define the outer dimensions of the square-shaped frame.
outer_length = 1.5
outer_width = 1.5
inside_padding =0.17649
extrusion_height = 0.00265

# Calculate the inner dimensions based on the given inside padding.
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding

# Create a rectangular base plate with the calculated inner dimensions.
inner_frame = (cq.Workplane("XY")
                 .rect(inner_width, inner_length)
                 .extrude(extrusion_height))

# Create the outer frame by adding the padding to the inner dimensions and extruding to the same height.
outer_frame = (cq.Workplane("XY")
                 .rect(outer_width, outer_length)
                 .extrude(extrusion_height))

# Subtract the inner frame from the outer frame to create the square-shaped frame with the specified inside padding.
result = outer_frame - inner_frame

# Save the result as an STL file.
result.val().exportStl("Const.stl")