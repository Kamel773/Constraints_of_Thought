from cadquery import cq

# Create a new CadQuery object
obj = cq.Workplane("XY")

# Draw a sketch of a square with a length and width of 0.86802 units
square = obj.rect(0.86802, 0.86802)

# Attach a semi-circle with a diameter of 0.86802 units to the top of the square
semicircle = square.edges('>').fillet(0.43401)

# Extrude the sketch to a height of 0.152284 units
result = semicircle.extrude(0.152284)

# Save the output as an STL file
result.val().exportStl("CoT.stl")