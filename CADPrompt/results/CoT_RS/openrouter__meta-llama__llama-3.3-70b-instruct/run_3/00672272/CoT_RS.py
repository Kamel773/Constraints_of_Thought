from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Define the dimensions
length = 0.647727
width = 0.051136
height = 0.025568
square_length = length / 16
square_height = height / 3

# Create the rectangle
rect = result.rect(length, width).extrude(height)
result = rect

# Create the squares
square1 = cq.Workplane('XY').rect(square_length, width).extrude(square_height)
result = result.union(square1.translate((length/2 - square_length/2, -width/2, height - square_height)))

square2 = cq.Workplane('XY').rect(square_length, width).extrude(square_height)
result = result.union(square2.translate((length/2 - square_length/2, width/2, height - square_height)))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")