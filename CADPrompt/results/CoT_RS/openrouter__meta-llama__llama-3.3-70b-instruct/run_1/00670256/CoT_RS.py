from cadquery import cq

# Define the dimensions of the pipe
length = 0.1875
width = 0.1875
height = 0.75
padding = 0.014063

# Create a new CadQuery assembly
pipe = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the internal hole by making a smaller rectangle and extruding it
hole = cq.Workplane('XY').rect(length - 2 * padding, width - 2 * padding).extrude(height)

# Subtract the internal hole from the pipe to create the wall
pipe = pipe.cut(hole)

# Rotate the pipe 90 degrees around the x-axis
pipe = pipe.rotate((1, 0, 0), (0, 0, 0), 90)

# Save the output as an STL file
pipe.val().exportStl("CoT_RS.stl")