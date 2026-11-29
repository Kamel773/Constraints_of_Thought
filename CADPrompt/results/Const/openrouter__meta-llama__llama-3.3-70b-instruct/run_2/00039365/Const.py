from cadquery import cq

# Define the points for the parallelogram
point1 = (0.6147, 0)
point2 = (1.500795, 0)
point3 = (0.886095, 0.354438)
point4 = (0, 0.354438)

# Create a new CadQuery object
result = cq.Workplane('XY').moveTo(point1[0], point1[1]).lineTo(point2[0], point2[1]).lineTo(point3[0], point3[1]).lineTo(point4[0], point4[1]).close().extrude(0.425326)

# Define the dimensions of the square
square_width = 0.306589
square_height = 0.25874

# Calculate the center of the parallelogram
center_x = (point1[0] + point3[0]) / 2
center_y = (point1[1] + point3[1]) / 2

# Create the square and position it at the center of the parallelogram
square = cq.Workplane('XY').rect(square_width, square_height).center(center_x, center_y).extrude(-0.425326)

# Subtract the square from the parallelogram to create the hole
result = result.cut(square)

# Export the result as an STL file
result.val().exportStl("Const.stl")