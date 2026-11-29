from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 0.75
width = 0.375
height = 0.015611

# Define the dimensions of the circular hole
hole_diameter = 0.09375
hole_padding_right = 0.015625
hole_padding_top = 0.015625

# Calculate the radius of the hole
hole_radius = hole_diameter / 2

# Create the rectangular base plate
rectangle = (cq.Workplane("XY")
              .rect(length, width)
              .extrude(height))

# Create the circular hole
hole = (cq.Workplane("XY")
         .circle(hole_radius)
         .extrude(height))

# Position the hole in the top right corner with specified padding
hole = hole.translate((length - hole_radius - hole_padding_right, width - hole_radius - hole_padding_top, 0))

# Perform a Boolean subtraction to create the hole in the rectangle
result = rectangle - hole

# Export the result as an STL file
result.val().exportStl("Const.stl")