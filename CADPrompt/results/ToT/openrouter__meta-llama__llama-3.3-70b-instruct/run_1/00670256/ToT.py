from cadquery import cq

cq = cq
# Define the dimensions of the pipe
length = 0.1875
width = 0.1875
height = 0.75
padding = 0.014063
# Create a rectangle with the given dimensions
rect = cq.Workplane("XY").rect(length, width)
# Extrude the rectangle to create the pipe
pipe = rect.extrude(height)
# Create a smaller rectangle for the internal padding
inner_rect = cq.Workplane("XY").rect(length - 2 * padding, width - 2 * padding)
# Extrude the smaller rectangle
inner_pipe = inner_rect.extrude(height)
# Subtract the inner pipe from the outer pipe to create the wall
wall = pipe.cut(inner_pipe)
# Rotate the wall 90 degrees around the x-axis
result = wall.rotate((1, 0, 0), (0, 0, 0), 90)
# Export the result as an STL file
result.val().exportStl("ToT.stl")