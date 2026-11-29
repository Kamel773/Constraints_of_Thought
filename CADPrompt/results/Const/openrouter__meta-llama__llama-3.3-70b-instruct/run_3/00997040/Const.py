from cadquery import cq

# Define the dimensions
length = 0.75
height = 0.0018
width = 0.042
square_side_length = 0.021
second_square_side_length = 0.0192
extrusion_depth = 0.84

# Create a new CadQuery object
result = cq.Workplane("XY").rect(length, width)

# Add the first square
result = result.union(cq.Workplane("XY").rect(square_side_length, square_side_length).translate((length - square_side_length, 0)).extrude(height))

# Add the second square
result = result.union(cq.Workplane("XY").rect(second_square_side_length, second_square_side_length).translate((length - second_square_side_length, square_side_length)).extrude(height))

# Extrude the shape
result = result.extrude(extrusion_depth - height)

# Export the result as an STL file
result.val().exportStl("Const.stl")