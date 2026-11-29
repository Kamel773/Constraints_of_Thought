from cadquery import cq

# Define the dimensions of the square base plate
length = 10
width = 5

diameter = 2
height = 5

# Create a square with the specified dimensions
square = (cq.Workplane("XY").rect(width, length).extrude(height))

# Create a circular cutout with the specified diameter
circular_cutout = (cq.Workplane("XY").circle(diameter/2).extrude(height))

# Position the circular cutout at the top-right corner of the square
circular_cutout = circular_cutout.translate((width - diameter/2, length - diameter/2, 0))

# Remove the quadrant of the circle from the corner of the square
sketch = square.cut(circular_cutout)

# Save the result as an STL file
sketch.val().exportStl("Const.stl")