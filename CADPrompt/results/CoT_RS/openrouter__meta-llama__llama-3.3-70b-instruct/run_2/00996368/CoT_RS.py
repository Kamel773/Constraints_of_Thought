from cadquery import cq

# Create a sketch of a rectangle
rect_sketch = cq.Sketch()
rect_sketch.rect(0.399631, 0.091591)

# Create a semi-hexagonal section
hex_sketch = cq.Sketch()
hex_sketch.arc((0, 0), (0.094404, 0), (0.047202,0.081603))
hex_sketch.arc((0.188808, 0), (0.094404, 0), (0.047202, -0.081603))

# Attach the semi-hexagonal section to the longer edge of the rectangle
combined_sketch = rect_sketch
combined_sketch = combined_sketch.faces().edges().fillet(0.01)

# Translate the hex_sketch before placing it
hex_sketch_translated = hex_sketch
hex_sketch_translated = cq.Workplane('XY').placeSketch(hex_sketch_translated).translate((0, 0.091591/2))

# Place the sketches and union them
combined_sketch = cq.Workplane('XY').placeSketch(combined_sketch).union(hex_sketch_translated)

# Extrude the combined sketch to form the 3D object
result = combined_sketch.extrude(0.133054)
result = result.faces().fillet(0.01)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")