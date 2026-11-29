import cadquery as cq
# Create a base sketch for the larger rectangle with dimensions 0.75 units in length and 0.75 units in width.
base_sketch = cq.Workplane("XY").rect(0.75, 0.75)
# Extrude the base sketch to the specified thickness of 0.00195 units.
base_solid = base_sketch.extrude(0.00195)
# Create a second sketch for the smaller rectangle with dimensions 0.281257 units in length and 0.0625 units in width,
# positioned to the right of the first rectangle, aligned halfway up its height.
smaller_sketch = cq.Workplane("XY").rect(0.281257, 0.0625).translate((0.75, 0, 0.000975))
# Extrude the smaller rectangle sketch to the specified thickness of 0.00195 units, aligning it with the larger rectangle.
smaller_solid = smaller_sketch.extrude(0.00195)
# Combine the two solids
result = base_solid.union(smaller_solid)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")