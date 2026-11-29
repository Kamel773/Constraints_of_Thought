from cadquery import cq

# Define the dimensions of the pipe
length = 0.06
width = 0.06
height = 0.75
padding = 0.0045

# Create a new CadQuery assembly
pipe = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the inner pipe by subtracting the padding from the dimensions
inner_pipe = cq.Workplane("XY").rect(length - 2 * padding, width - 2 * padding).extrude(height)

# Subtract the inner pipe from the outer pipe to create the hollow pipe
hollow_pipe = pipe.cut(inner_pipe)

# Save the hollow pipe as an STL file
hollow_pipe.val().exportStl("CoT_RS.stl")