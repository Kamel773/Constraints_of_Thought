from cadquery import cq

# Define the outer dimensions of the rectangular pipe.
length = 0.06
width = 0.06
height = 0.75

# Calculate the inner dimensions by subtracting the padding from the outer dimensions.
inner_length = length - 2*0.0045
inner_width = width - 2*0.0045
inner_height = height

# Create the outer rectangular shape of the pipe.
outer_shape = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the inner rectangular shape of the pipe.
inner_shape = cq.Workplane("XY").rect(inner_length, inner_width).extrude(height)

# Subtract the inner shape from the outer shape to create the pipe.
pipe_shape = outer_shape - inner_shape

# The extrusion is already considered in the creation of the outer and inner shapes.
final_pipe = pipe_shape

# Export the final pipe as an STL file.
final_pipe.val().exportStl("Const.stl")