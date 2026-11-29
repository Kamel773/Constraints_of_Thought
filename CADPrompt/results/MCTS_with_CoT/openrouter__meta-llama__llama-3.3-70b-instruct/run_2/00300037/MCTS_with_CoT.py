import cadquery as cq
# Create a U-shaped sketch on the X-Y plane with dimensions 0.75 units in length and 0.199115 units in width.
U_shape = (cq.Workplane("XY")
              .rect(0.75, 0.199115)
              .extrude(-0.165929))
# Create two square sketches positioned at the bottom left and bottom right corners of the U-shaped object with dimensions of 0.126106 units by 0.225664 units.
left_square = (cq.Workplane("XY")
                 .rect(0.126106, 0.225664)
                 .translate((0, -0.199115/2 - 0.225664/2))
                 .extrude(-0.165929))
right_square = (cq.Workplane("XY")
                  .rect(0.126106, 0.225664)
                  .translate((0.75 - 0.126106, -0.199115/2 - 0.225664/2))
                  .extrude(-0.165929))
# Combine the U-shaped object and the two square objects
result = U_shape.union(left_square).union(right_square)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")