from cadquery import cq

# Define the dimensions
outer_length = 1.5
outer_width = 1.5
inside_padding = 0.17649
extrusion_height = 0.00265

# Calculate the inner dimensions
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding

# Create a new CadQuery object
result = cq.Workplane('XY').rect(outer_length, outer_width).extrude(extrusion_height)

# Subtract the inner rectangle from the outer rectangle
result = result.faces('>Z').rect(inner_length, inner_width).cutThruAll()

# Save the result as an STL file
result.val().exportStl("CoT.stl")