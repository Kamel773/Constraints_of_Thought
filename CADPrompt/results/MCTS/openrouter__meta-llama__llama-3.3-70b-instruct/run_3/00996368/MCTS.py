from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.399631 units in width and 0.091591 units in height.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.399631, 0.091591)

# Step 2: Attach a semi-hexagonal section to the longer edge of the rectangle.
semi_hex_sketch = cq.Sketch()
semi_hex_sketch.moveTo((0, 0)).line((0.188808, 0)).line((0.094404, 0.081695)).line((0, 0.081695)).line((-0.094404, 0.081695)).line((-0.188808, 0))
combined_sketch = rect_sketch.combine(semi_hex_sketch)

# Step 3: Extrude the combined sketch of the rectangle and semi-hexagonal section by 0.133054 units to form the 3D object.
result = combined_sketch.extrude(0.133054)
result.val().exportStl("MCTS.stl")