from cadquery import cq

# Define the outer dimensions and padding
outer_length = 1.5
outer_width = 1.5
padding = 0.17649
height = 0.00265

# Calculate the inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width - 2 * padding

# Create a new CadQuery object
result = cq.Workplane('XY').rect(outer_length, outer_width).extrude(height)

# Subtract the inner rectangle from the outer rectangle
tube = result.faces('+Z').rect(outer_length, outer_width).extrude(-height).faces('-Z').rect(inner_length, inner_width).cutThruAll()

# Save the result to an STL file
tube.val().exportStl("CoT_RS.stl")