import cadquery as cq
import math
# Step 1: Draw a regular hexagon with side length 0.61859 units centered at the origin
side_length = 0.61859
hex_radius = side_length / (2 * math.sin(math.pi / 6))
hex_sketch = cq.Workplane("XY").polygon(6, 2 * hex_radius)
# Step 2: Extrude the hexagonal sketch by 0.214286 units along the Z axis
hex_head = hex_sketch.extrude(0.214286)
# Step 3: Draw a circle with a diameter of 0.321427 units centered on the same origin as the hexagon, on the top face
bolt_diameter = 0.321427
bolt_length = 0.75025
bolt = hex_head.faces("+Z").workplane().circle(bolt_diameter / 2).extrude(bolt_length)
# Export the result
bolt.val().exportStl("MCTS_with_CoT.stl")