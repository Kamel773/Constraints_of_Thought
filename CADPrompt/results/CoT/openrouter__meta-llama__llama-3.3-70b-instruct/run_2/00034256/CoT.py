from cadquery import cq

# Create a new CadQuery assembly
assembly = cq.Assembly()

# Create a U-shaped sketch
U_shape = (cq.Sketch()
             .rect(0.75, 0.3, mode='center')
             .vertices()
             .fillet(0.05)
             )

# Create a rectangle to close the open part of the U-shape
rectangle = (cq.Sketch()
               .rect(0.75 + 0.45, 0.3, mode='center')
               )

# Combine the U-shape and rectangle sketches
combined_sketch = U_shape.union(rectangle)

# Extrude the combined sketch to form a 3D object
result = (cq.Workplane('XY')
           .placeSketch(combined_sketch)
           .extrude(0.15)
           .faces('>Z').fillet(0.05)
           .workplane(offset=0.15, invert=True)
           .rect(0.75, 0.3, mode='center')
           .extrude(0.3)
           )

# Save the result as an STL file
result.val().exportStl('CoT.stl')