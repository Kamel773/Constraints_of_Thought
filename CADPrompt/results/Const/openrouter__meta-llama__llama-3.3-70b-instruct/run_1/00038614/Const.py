from cadquery import cq

# Define the outer dimensions of the square-shaped frame
outer_length = 1.5
outer_width = 1.5
inside_padding = 0.17649
extrusion_height = 0.00265

# Calculate the inner dimensions based on the given inside padding
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding

# Create a rectangular base plate with the calculated inner dimensions
base_plate = (cq.Workplane("XY")
               .rect(inner_length, inner_width)
               .extrude(extrusion_height))

# Create the outer frame by adding the padding to the base plate dimensions
outer_frame = (cq.Workplane("XY")
                .rect(outer_length, outer_width)
                .extrude(extrusion_height))

# Subtract the inner base plate from the outer frame to create the final square-shaped frame
frame = outer_frame - base_plate

# Export the frame as an STL file
frame.val().exportStl("Const.stl")