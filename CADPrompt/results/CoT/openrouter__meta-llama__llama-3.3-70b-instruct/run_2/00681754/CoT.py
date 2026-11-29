from cadquery import cq

# Create a sketch of the rectangle
rect = cq.Workplane("XY").rect(1.09115, 1.5)

# Extrude the rectangle to form the block
block = rect.extrude(0.361568)

# Create a sketch of a circle at the center of the top face of the block
circle = block.faces("top").workplane().circle(0.427203/2)

# Extrude the circle to form the cylinder
cylinder = circle.extrude(0.271176)

# Combine the block and the cylinder
result = block.union(cylinder)

# Save the result as an STL file
result.val().exportStl("CoT.stl")