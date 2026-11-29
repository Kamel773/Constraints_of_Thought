from cadquery import cq

# Create a sketch of a rectangle
rect_sketch = cq.Sketch()
rect_sketch = rect_sketch.rect(0.399631, 0.091591)

# Create a semi-hexagonal section
hex_sketch = cq.Sketch()
hex_sketch = hex_sketch.sector(0.188808/2, 60, 120)

# Attach the semi-hexagonal section to the longer edge of the rectangle
combined_sketch = rect_sketch.union(hex_sketch.moved(cq.Location(cq.Vector(-0.399631/2 + 0.188808/2, -0.091591/2 + 0.188808/2, 0), cq.Vector(0, 0, 1), cq.Vector(1, 0, 0).rotate(cq.Vector(0, 0, 1), 0))).scale(1, 2/3))

# Extrude the combined sketch by 0.133054 units
result = combined_sketch.extrude(0.133054)
result.val().exportStl("CoT.stl")