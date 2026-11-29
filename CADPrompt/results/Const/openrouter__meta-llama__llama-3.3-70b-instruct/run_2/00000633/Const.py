from cadquery import cq

# Define the dimensions of the rectangular block
length = 0.75
width = 0.1875
height = 0.00391

# Create a rectangular base plate with the given dimensions
rectangular_block = cq.Workplane("XY").rect(length, width).extrude(height)

# Define the diameter of the circular hole
hole_diameter = 0.12512

# Calculate the radius of the circular hole
hole_radius = hole_diameter /2

# Create a circular hole in the center of the rectangle
circular_hole = cq.Workplane("XY").circle(hole_radius).extrude(height)

# Perform a Boolean subtraction to remove the hole from the block
result = rectangular_block - circular_hole

# Export the result as an STL file
result.val().exportStl("Const.stl")