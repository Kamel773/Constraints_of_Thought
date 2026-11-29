import cadquery as cq
# Create a regular hexagon with a side length of 1.50001 units as the base sketch.
hexagon = cq.Workplane("XY").polygon(6, 1.50001)
# Extrude the hexagon to a height of 0.409382 units to create the base solid.
base_solid = hexagon.extrude(0.409382)
# Draw a smaller square with side lengths of 0.867904 units, centered at the same point as the hexagon.
square = cq.Workplane("XY").rect(0.867904, 0.867904).rotateAboutCenter((0,0,1), 45)
# Extrude this square upwards by 0.272921 units to create the appearance of a square placed on top of a hexagon.
top_solid = square.extrude(0.272921)
# Combine the base solid and the top solid.
result = base_solid.union(top_solid)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")