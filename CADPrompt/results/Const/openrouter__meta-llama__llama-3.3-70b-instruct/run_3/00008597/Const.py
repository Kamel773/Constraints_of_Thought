from cadquery import cq

# Define the length and width of the square base.
length = 1.5
width = 1.5

# Create a square base plate with the defined dimensions.
square_base = cq.Workplane("XY").rect(length, width)

# Extrude the square base to a specified height.
height = 0.75
result = square_base.extrude(height)

# Export the result as an STL file.
result.val().exportStl("Const.stl")