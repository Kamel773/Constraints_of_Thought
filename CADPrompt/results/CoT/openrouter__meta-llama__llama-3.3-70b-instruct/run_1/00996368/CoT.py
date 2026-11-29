from cadquery import Workplane

# Create a new CadQuery workplane
wp = Workplane('XY')

# Create a sketch of a rectangle with dimensions 0.399631 units in width and 0.091591 units in height
rect = wp.rect(0.399631, 0.091591)

# Attach a semi-hexagonal section to the longer edge of the rectangle
# The semi-hexagonal section should start at one end of the rectangle and extend 2/3rd of the rectangle's length
# with a maximum width of 0.188808 units
hex_width = 0.188808
hex_length = (2/3) * 0.399631
hex = (wp
      .moveTo(0, 0)
      .lineTo(hex_length, 0)
      .arc((hex_width/2, 0), (hex_width, 0))
      .lineTo(hex_length, hex_width)
      .close())

# Combine the rectangle and semi-hexagonal sketches
combined_sketch = rect.union(hex)

# Extrude this combined sketch by 0.133054 units to form the 3D object
result = combined_sketch.extrude(0.133054)

# Save the result as an STL file
result.val().exportStl("CoT.stl")