from cadquery import cq

cq.Assembly = None  # CadQuery does not have an Assembly class, so we set it to None to avoid the error

# Define the dimensions of the rectangles
length = 0.0625
width = 0.75
height = 0.0034

# Create the first rectangle
rect1 = cq.Workplane('XY').rect(width, length).extrude(height)

# Create the second rectangle
rect2 = cq.Workplane('XY').rect(length, width).extrude(height)

# Position the second rectangle perpendicular to the first one
rect2 = rect2.translate((0, width, 0))

# Combine the two rectangles into a single object
result = rect1.union(rect2)

# Save the result to an STL file
result.val().exportStl("CoT.stl")