import cadquery as cq
# Create a sketch of a circle with a diameter of 0.358436 units.
result = cq.Workplane('XY').circle(0.358436 / 2).extrude(0.029536)
# Sketch a long thin rectangle at the edge of the circle with specified dimensions and overlap
rectangle = (cq.Workplane('XY')
              .rect(0.592709, 0.192347, centered=False)
              .extrude(0.592709 * 7))
# Create a small circular hole near the top edge of the rectangle with a diameter of 0.052367 units, positioned 0.048552 units from the edge of the rectangle.
cutout = (cq.Workplane('XY')
           .circle(0.052367 / 2)
           .translate((0.048552, 0, 0.592709 * 7 - 0.048552))
           .extrude(0.029536, combine=False))
# Combine all the shapes into one solid, accounting for overlap and cutout
combined = (result
             .union(rectangle.translate((0, -0.02193, 0)))
             .cut(cutout))
# Export the final solid as an STL file
combined.val().exportStl("MCTS_with_CoT.stl")