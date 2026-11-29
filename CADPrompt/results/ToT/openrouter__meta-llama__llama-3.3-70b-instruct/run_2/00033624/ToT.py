# Import the necessary libraries
from cadquery import cq

# Define the dimensions
length = 0.21429
width = 0.75
height = 0.21429
diameter = 0.05371
padding = 0.048699

# Create a rectangle
rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate the position of the holes
hole_position_x = length / 2 - padding
hole_position_y = width / 2

# Create the first hole
hole1 = cq.Workplane("XY").circle(diameter / 2).extrude(-height)

# Create the second hole
hole2 = cq.Workplane("XY").circle(diameter / 2).extrude(-height)

# Position the holes
holes = hole1.union(hole2).translate((hole_position_x, hole_position_y, 0)).union(hole1.translate((-hole_position_x, hole_position_y, 0)))

# Subtract the holes from the rectangle
result = rect.cut(holes)

# Export the result as an STL file
result.val().exportStl("ToT.stl")