from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY')

# Create a sketch of a square with each side measuring 0.32592 units
square = (cq.Workplane('XY')
              .rect(0.32592, 0.32592))

# Create a sketch of a right-angle triangle and attach it to the top of the square
triangle = (cq.Workplane('XY')
              .moveTo(0, 0.32592)
              .lineTo(0.32592, 0.32592)
              .lineTo(0.32592, 0)
              .lineTo(0, 0)
              .close())

# Combine the square and triangle sketches
combined_sketch = square.union(triangle)

# Extrude the combined sketch by 0.023387 units to form the 3D object
result = (cq.Workplane('XY')
           .add(combined_sketch)
           .extrude(0.023387))

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")