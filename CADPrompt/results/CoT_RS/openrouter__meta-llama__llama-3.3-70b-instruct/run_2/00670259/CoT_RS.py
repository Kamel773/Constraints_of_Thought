from cadquery import cq

# Define the dimensions of the pipe
length = 0.06
width = 0.06
height = 0.75
padding = 0.0045

# Calculate the inner dimensions of the pipe
inner_length = length - 2 * padding
inner_width = width - 2 * padding

# Create the outer rectangle
outer_rect = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the inner rectangle
inner_rect = cq.Workplane('XY').rect(inner_length, inner_width).extrude(height)

# Subtract the inner rectangle from the outer rectangle to create the pipe
pipe = outer_rect.cut(inner_rect)

# Save the pipe as an STL file
pipe.val().exportStl('CoT_RS.stl')