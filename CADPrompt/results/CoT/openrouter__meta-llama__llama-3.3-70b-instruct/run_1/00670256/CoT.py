from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Define the dimensions of the pipe
length =0.1875
width = 0.1875
height =0.75
padding = 0.014063

# Calculate the internal dimensions of the pipe
internal_length = length - 2 * padding
internal_width = width -2 * padding

# Create the external pipe shape
external_pipe = result.rect(length, width).extrude(height)

# Create the internal pipe shape
internal_pipe = result.rect(internal_length, internal_width).extrude(height)

# Subtract the internal shape from the external shape to create the pipe
pipe = external_pipe - internal_pipe

# Rotate the pipe 90 degrees around the x-axis
pipe = pipe.rotate((1, 0, 0), (0, 0, 0), 90)

# Add the pipe to the assembly
result = pipe

# Save the result to an STL file
result.val().exportStl("CoT.stl")