from cadquery import Assembly, Workplane

# Create a new CadQuery assembly
result = Assembly()

# Create a sketch of the rectangle
rect = Workplane('XY').rect(1.09115, 1.5)

# Extrude the rectangle to form the block
block = rect.extrude(0.361568)

# Add the block to the assembly
result = result.add(block)

# Create a sketch of a circle at the center of the top face of the block
circle = Workplane('XY').circle(0.427203/2).extrude(0.271176)

# Add the cylinder to the assembly, positioned at the center of the top face of the block
result = result.add(circle.translate((1.09115/2, 1.5/2, 0.361568)))

# Save the result to an STL file
result.exportStl("CoT.stl")