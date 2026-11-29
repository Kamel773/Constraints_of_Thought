from cadquery import cq

# Define the outer dimensions and the padding
outer_length = 1.5
outer_width = 1.5
padding = 0.17649
height = 0.00265

# Calculate the inner dimensions
inner_length = outer_length - 2 * padding
inner_width = outer_width -2 * padding

# Create the outer rectangle
outer_rect = cq.Workplane("XY").rect(outer_length, outer_width).extrude(height)

# Create the inner rectangle
inner_rect = cq.Workplane("XY").rect(inner_length, inner_width).extrude(height)

# Create the frame by subtracting the inner rectangle from the outer rectangle
frame = outer_rect.cut(inner_rect)

# Save the result as an STL file
frame.val().exportStl("CoT.stl")