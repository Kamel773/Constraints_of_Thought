from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
assembly = Assembly()

# Define the dimensions of the rectangles
length = 0.0625
width = 0.75
height = 0.0034

# Create the first rectangle
rect1 = Workplane("XY").rect(width, length).extrude(height)

# Create the second rectangle
rect2 = Workplane("XY").rect(length, width).extrude(height)

# Position the second rectangle perpendicular to the first one
rect2 = rect2.translate((0, width, 0))

# Add the rectangles to the assembly
assembly.add(rect1)
assembly.add(rect2)

# Save the assembly as an STL file
assembly.val().exportStl("CoT.stl")