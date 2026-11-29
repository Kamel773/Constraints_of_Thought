# Import the CadQuery library
from cadquery import cq

# Define the dimensions
length = 0.75
height = 0.0018
square_side_length_1 = 0.021
square_side_length_2 = 0.0192
depth = 0.84

# Create a new CadQuery object
obj = cq.Workplane("XY").rect

# Sketch the thin rectangle
rectangle = obj(length, height).center(True)

# Sketch the first square
square_1 = obj(square_side_length_1, square_side_length_1).center(True).translate((length - square_side_length_1 / 2, height / 2))

# Sketch the second square
square_2 = obj(square_side_length_2, square_side_length_2).center(True).translate((length - square_side_length_2 / 2, height + square_side_length_1 / 2 + square_side_length_2 / 2))

# Combine the sketches to form the side profile
side_profile = rectangle.union(square_1).union(square_2)

# Extrude the side profile to form the 3D object
result = side_profile.extrude(depth)

# Align and position the sketched shapes to ensure a closed and cohesive side profile before extrusion
result = result.faces('>Z').fillet(0.001)

# Save the output as an STL file
result.val().exportStl('MCTS.stl')