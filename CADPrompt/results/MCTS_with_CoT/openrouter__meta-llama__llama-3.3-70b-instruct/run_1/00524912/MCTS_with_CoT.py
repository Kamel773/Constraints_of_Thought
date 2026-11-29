import cadquery as cq
# Create the larger rectangle
larger_rect = cq.Workplane("XY").rect(0.416808, 0.033235).extrude(0.75)
# Create the smaller rectangle
smaller_rect = (cq.Workplane("YZ")
                  .rect(0.065736, 0.211685)
                  .extrude(0.411987)
                  .rotateAboutCenter((0, 0, 1), 90)
                  .translate((0, 0.033235 / 2 + 0.0065309, 0)))
# Combine the larger rectangle and the smaller rectangle into a single CAD model
result = larger_rect.union(smaller_rect)
# Add a fillet to the edge where the smaller rectangle connects to the larger rectangle
result = result.fillet(0.01)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")