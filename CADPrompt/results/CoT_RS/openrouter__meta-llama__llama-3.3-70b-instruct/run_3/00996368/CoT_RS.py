from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Sketch()
rect.rect(0.399631, 0.091591)

# Create a semi-hexagonal section
semi_hex = cq.Sketch()
semi_hex.arc((0, 0), 0.188808/2, 0, 60)

# Combine the rectangle and semi-hexagonal section
combined_sketch = rect.union(semi_hex.moved(cq.Location(cq.Vector(-0.199631/2 + 0.188808/4, 0.091591/2, 0))))

# Extrude the combined sketch to form the 3D object
result = combined_sketch.extrude(0.133054)

# Save the 3D object as an STL file
result.val().exportStl("CoT_RS.stl")