from cadquery import cq

# Step 1: Create a rectangular sketch with specified dimensions.
rectangular_sketch = cq.Sketch()
rectangular_sketch.rect(0.399631, 0.091591)

# Step 2: Attach a semi-hexagonal section to the longer edge of the rectangle.
semi_hex_width = 0.188808
semi_hex_length = (2/3) * 0.399631
semi_hex_sketch = cq.Sketch()
semi_hex_sketch.move(to=(0, 0))
semi_hex_sketch.line(to=(semi_hex_length, 0))
semi_hex_sketch.line(to=(semi_hex_length + semi_hex_width/2, semi_hex_width/2))
semi_hex_sketch.line(to=(semi_hex_length, semi_hex_width))
semi_hex_sketch.line(to=(0, semi_hex_width))
semi_hex_sketch.close()
combined_sketch = rectangular_sketch.combine(semi_hex_sketch)

# Step 3: Extrude the combined sketch to form the 3D object.
extlude_depth = 0.133054
result = combined_sketch.extrude(extrude_depth)
result.val().exportStl("Const.stl")