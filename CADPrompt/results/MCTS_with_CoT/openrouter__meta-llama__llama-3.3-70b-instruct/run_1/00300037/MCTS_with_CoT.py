import cadquery as cq
# Create a U-shaped sketch with dimensions 0.75 units in length and 0.199115 units in width on the X-Y plane.
U_shape = (cq.Workplane("XY")
             .rect(0.75, 0.199115)
             .extrude(0.165929)
             .faces("<Z")
             .rect(0.624885, 0.199115)
             .cutThruAll())
# Create two square sketches positioned at the bottom left and bottom right corners of the U-shaped object with dimensions of 0.126106 units by 0.225664 units.
square_left = (cq.Workplane("XY")
                .moveTo(-0.375, -0.199115/2)
                .rect(0.126106, 0.225664)
                .extrude(0.165929))
square_right = (cq.Workplane("XY")
                 .moveTo(0.375 - 0.126106, -0.199115/2)
                 .rect(0.126106, 0.225664)
                 .extrude(0.165929))
# Combine the U-shaped object and the two squares
result = U_shape.union(square_left).union(square_right)
# Export the final solid using .val().exportStl("MCTS_with_CoT.stl")
result.val().exportStl("MCTS_with_CoT.stl")