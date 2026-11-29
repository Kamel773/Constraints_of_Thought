from cadquery import cq

# Draw a sketch of a square with a length and width of 1.5 units each
square = cq.Workplane("XY").rect(1.5, 1.5)

# Extrude the square to a height of 0.1125 units
square = square.extrude(0.1125)

# Create a very small hole in the center of the square with a diameter of 0.15 units
hole = cq.Workplane("XY").circle(0.15/2).extrude(0.1125)

# Subtract the hole from the square
result = square - hole

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")