# Import the necessary library
from cadquery import cq

# Create a sketch of a rectangle with dimensions 0.399631 units in width and 0.091591 units in height.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.399631, 0.091591)

# Attach a semi-hexagonal section to the longer edge of the rectangle, starting at one end and extending 2/3rd of the rectangle's length with a maximum width of 0.188808 units.
semi_hexagon_sketch = cq.Sketch()
semi_hexagon_sketch.moveTo((0, 0)).line((0.188808, 0)).threePointArc((0.094404, 0.047121), (0, 0.047121))
combined_sketch = rect_sketch.union(semi_hexagon_sketch)

# Extrude the combined sketch of the rectangle and semi-hexagonal section by 0.133054 units to form the 3D object.
result = cq.Workplane('XY').placeSketch(combined_sketch).extrude(0.133054)
result.val().exportStl("MCTS.stl")