from cadquery import cq

# Define the outer dimensions of the rectangular pipe.
length = 0.06
width = 0.06
height = 0.75
padding = 0.0045

# Calculate the inner dimensions by subtracting the padding from the outer dimensions.
inner_length = length - 2 * padding
inner_width = width - 2 * padding

# Create a rectangular base plate with the outer dimensions.
rectangular_base = cq.Workplane("XY").rect(length, width)

# Extrude the base plate to the specified height to form the outer pipe.
outer_pipe = rectangular_base.extrude(height)

# Create a rectangular hole with the inner dimensions.
rectangular_hole = cq.Workplane("XY").rect(inner_length, inner_width)

# Extrude the hole to the same height as the outer pipe.
inner_pipe = rectangular_hole.extrude(height)

# Subtract the inner pipe from the outer pipe to create the final hollow pipe.
final_pipe = outer_pipe.cut(inner_pipe)

# Save the final pipe as an STL file.
final_pipe.val().exportStl("Const.stl")