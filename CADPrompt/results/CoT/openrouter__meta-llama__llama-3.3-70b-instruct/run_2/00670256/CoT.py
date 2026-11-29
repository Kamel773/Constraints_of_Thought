from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Define the dimensions of the pipe
length = 0.1875
width = 0.1875
height = 0.75
padding = 0.014063

# Calculate the internal dimensions of the pipe
internal_length = length - 2 * padding
internal_width = width - 2 * padding

# Create the external rectangle
external_rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the internal rectangle
internal_rect = cq.Workplane("XY").rect(internal_length, internal_width).extrude(height)

# Subtract the internal rectangle from the external rectangle to create the pipe
pipe = external_rect.cut(internal_rect)

# Rotate the pipe 90 degrees around the x-axis
pipe = pipe.rotate((1, 0, 0), (0, 0, 0), 90)

# Export the result as an STL file
pipe.val().exportStl("CoT.stl")