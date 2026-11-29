from cadquery import cq

cq.Workplane
# Create a new CadQuery assembly is not needed as we can directly create the workplane and add the shapes to it

# Define the dimensions of the rectangles
length = 0.0625
width = 0.75
height = 0.0034

# Create the first rectangle
rect1 = cq.Workplane('XY').rect(length, width).extrude(height)

# Create the second rectangle
rect2 = cq.Workplane('XY').rect(width, length).extrude(height)

# Position the second rectangle perpendicular to the first one
rect2 = rect2.translate((length, 0, 0))

# Combine the rectangles into a single shape
result = rect1.union(rect2)

# Save the assembly as an STL file
result.val().exportStl("CoT_RS.stl")