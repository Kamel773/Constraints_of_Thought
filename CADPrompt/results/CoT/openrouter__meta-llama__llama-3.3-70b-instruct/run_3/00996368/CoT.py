from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.399631, 0.091591)

# Create a semi-hexagonal section
hex_section = (cq.Workplane("XY")
                  .moveTo(0, 0)
                  .lineTo(0.188808/2, 0)
                  .arc((0.188808/2), (math.pi/3))
                  .lineTo(0, 0.188808)
                  .close())

# Import the math module for using math.pi
import math

# Attach the semi-hexagonal section to the longer edge of the rectangle
combined_sketch = rect.union(hex_section.translate((0, 0)).scale((2/3)*0.399631/0.188808, 1))

# Extrude the combined sketch by 0.133054 units to form the 3D object
result = combined_sketch.extrude(0.133054)

# Save the output as an STL file
result.val().exportStl("CoT.stl")