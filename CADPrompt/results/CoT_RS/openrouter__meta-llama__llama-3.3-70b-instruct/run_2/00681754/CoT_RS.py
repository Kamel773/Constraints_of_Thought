from cadquery import cq

# Create a sketch of the rectangle
rect_sketch = cq.Workplane("XY").rect(1.09115, 1.5)

# Extrude the sketch to form the block
block = rect_sketch.extrude(0.361568)

# Create a sketch of the circle on the top face of the block
circle_sketch = cq.Workplane("XY").circle(0.427203/ 2).translate((1.09115/ 2, 1.5 / 2))

# Extrude the circle sketch to form the cylinder
cylinder = circle_sketch.extrude(0.271176)

# Combine the block and the cylinder
result = block.union(cylinder)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")