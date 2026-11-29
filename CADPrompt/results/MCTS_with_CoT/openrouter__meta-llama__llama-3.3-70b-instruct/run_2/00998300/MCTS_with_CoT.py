import cadquery as cq
# Create a sketch of a long vertical rectangle with dimensions 0.036 meters in length and 0.0135 meters in width.
vertical_rect = cq.Workplane('XY').rect(0.036, 0.0135)
# Extrude the vertical rectangle to a height of 0.9 meters.
vertical_rect = vertical_rect.extrude(0.9)
# Create a sketch of a smaller horizontal rectangle with dimensions 0.24 meters in length and 0.0135 meters in width, positioned 0.15 meters below the top of the vertical rectangle.
horizontal_rect = cq.Workplane('XY').rect(0.24, 0.0135).translate((0, 0, 0.9 - 0.15))
# Extrude the horizontal rectangle by 0.036 meters to complete the T-shaped structure.
horizontal_rect = horizontal_rect.extrude(0.036)
# Create a compound of the vertical and horizontal rectangles.
result = vertical_rect.union(horizontal_rect)
# Create a fillet to smooth the connection between the vertical and horizontal rectangles.
result = result.fillet(0.001)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")