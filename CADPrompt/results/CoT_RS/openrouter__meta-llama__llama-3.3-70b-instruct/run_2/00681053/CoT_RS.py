from cadquery import cq

# Create a new CadQuery assembly
# The cq module does not have an Assembly attribute. We can create parts and assemblies using the Workplane.

# Define the dimensions of the rectangles
length = 0.46077
width = 0.75
height = 0.04877

# Create the first rectangle
rect1 = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the second rectangle
rect2 = cq.Workplane('XY').rect(length, width).extrude(height)

# Position and orient the rectangles to form an open book shape
rect1 = rect1.translate((0, -width/2, 0))
rect2 = rect2.translate((0, width/2, 0)).rotateAboutCenter((0, 0, 1), 30)  # adjust the angle as needed

# Combine the rectangles into a single object
book = rect1.union(rect2)

# Save the object as an STL file
book.val().exportStl("CoT_RS.stl")