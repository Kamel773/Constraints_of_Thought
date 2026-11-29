from cadquery import cq

# Define the outer dimensions of the rectangular pipe
length = 0.06
width = 0.06
height = 0.75
padding = 0.0045

# Calculate the inner dimensions by subtracting the padding from the outer dimensions
inner_length = length - 2 * padding
inner_width = width - 2 * padding

# Create a rectangular base plate with the outer dimensions
outer_rect = cq.Workplane("XY").rect(length, width)

# Create a rectangular hole with the inner dimensions
inner_rect = cq.Workplane("XY").rect(inner_length, inner_width)

# Extrude the outer rectangle to the specified height
top_face = outer_rect.extrude(height)

# Extrude the inner rectangle to the specified height
hole = inner_rect.extrude(height)

# Subtract the inner extrusion from the outer extrusion to create the pipe
pipe = top_face.cut(hole)

# Export the pipe to an STL file
pipe.val().exportStl("Const.stl")