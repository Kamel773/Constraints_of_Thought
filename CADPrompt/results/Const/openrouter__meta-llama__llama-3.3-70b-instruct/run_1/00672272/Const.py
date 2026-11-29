from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 0.647727
width = 0.051136
height = 0.025568

# Create a rectangular base plate with specified dimensions
rect_base = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate the dimensions of the small squares
square_length = length / 16
square_width = width
square_extrusion_height = height / 3

# Create two small squares
square1 = cq.Workplane("XY").rect(square_length, square_width).extrude(square_extrusion_height)
square2 = cq.Workplane("XY").rect(square_length, square_width).extrude(square_extrusion_height)

# Position the squares symmetrically on the center of the rectangle's shorter edges
square1 = square1.translate((length / 2 - square_length / 2, -width / 2, 0))
square2 = square2.translate((-(length / 2 - square_length / 2), -width / 2, 0))

# Combine the rectangular base plate and the small squares
result = rect_base.union(square1).union(square2)

# Export the result as an STL file
result.val().exportStl("Const.stl")