from cadquery import Assembly, Color, cq

# Create a new assembly
assy = Assembly()

# Define the dimensions of the rectangles
length = 0.46077
width = 0.75
height = 0.048077

# Create the first rectangle
rect1 = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height))

# Create the second rectangle
rect2 = (cq.Workplane("XY")
           .rect(length, width)
           .extrude(height))

# Position and orient the rectangles to form an open book shape
rect1 = rect1.translate((0, 0, height))
rect2 = rect2.translate((0.230385, 0, height)).rotate((0, 0, 0), (0, 0, 1), 45)

# Combine the rectangles into a single object
book = rect1.union(rect2)

# Export the object as an STL file
book.val().exportStl("ToT.stl")