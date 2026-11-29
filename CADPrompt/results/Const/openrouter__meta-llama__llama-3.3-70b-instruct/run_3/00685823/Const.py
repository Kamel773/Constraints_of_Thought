from cadquery import cq

# Define the dimensions of the square base
length = 0.668421
width =0.334211

diameter = 0.2625
height =0.668421

# Create a square with the specified dimensions
square = cq.Workplane("XY").rect(width, length).extrude(height)

# Create a circular cutout with the specified diameter
circular_cutout = cq.Workplane("XY").circle(diameter/2).extrude(height)

# Position the circular cutout at the top-right corner of the square
square_with_cutout = (square
                     .cut(cq.Workplane("XY").circle(diameter/2).translate((width - diameter/2, length - diameter/2, 0)).extrude(height))
                      )

# Save the result as an STL file
square_with_cutout.val().exportStl("Const.stl")