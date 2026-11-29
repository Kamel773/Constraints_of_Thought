from cadquery import cq

# Create a sketch of a rectangle with dimensions 0.399631 units in width and 0.091591 units in height.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.399631, 0.091591)

# Attach a semi-hexagonal section to the longer edge of the rectangle, starting at one end and extending 2/3rd of the rectangle's length with a maximum width of 0.188808 units.
semi_hex_sketch = cq.Sketch()
# Since cadquery's Sketch object does not have a semiHexagon method or polyline method, we will use the polyline method of the workplane to create a semi-hexagon.
semi_hex_wp = cq.Workplane("XY").polyline([(0, 0), (0.188808, 0), (0.188808 * 0.75, 0.091591 * 2/3), (0, 0.091591 * 2/3)])
combined_sketch = rect_sketch.union(semi_hex_wp.val().faces().wires())

# Extrude the combined sketch of the rectangle and semi-hexagonal section by 0.133054 units to form the 3D object.
result = cq.Workplane("XY").placeSketch(combined_sketch).extrude(0.133054)
result.val().exportStl("MCTS.stl")