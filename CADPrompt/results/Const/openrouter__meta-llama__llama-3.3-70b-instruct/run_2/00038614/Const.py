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
base_plate = cq.Workplane('XY').rect(inner_width, inner_length).extrude(extrusion_height)

# Create the outer frame by adding the padding to the base plate
outer_frame = cq.Workplane('XY').rect(outer_width, outer_length).extrude(extrusion_height)

# Subtract the base plate from the outer frame to form the final frame
frame = outer_frame.cut(base_plate)

# Export the frame as an STL file
frame.val().exportStl("Const.stl")