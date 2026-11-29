from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').polyline([(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438), (0.6147, 0)]).close().extrude(0.425326)

# Draw a square inside the extruded parallelogram
square_size_x = 0.306589
square_size_y = 0.25874
square = cq.Workplane('XY').rect(square_size_x, square_size_y).extrude(-0.425326)

# Calculate the position to center the square within the parallelogram
center_x = (0.6147 +1.500795) / 2 - square_size_x / 2
center_y = 0.354438 / 2 - square_size_y / 2

# Position the square and subtract it from the result
result = result - cq.Workplane('XY').add(square).translate((center_x, center_y, 0))

# Save the result as an STL file
result.val().exportStl('CoT.stl')