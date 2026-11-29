from cadquery import cq

# Step 1: Sketch a U-shaped rectangle
U_shape = (cq.Workplane("XY")
              .rect(0.75, 0.199115)
              .extrude(0.165929)
              )

# Step 3: Create two square sketches
square_left = (cq.Workplane("XY")
                .rect(0.126106, 0.225664)
                .translate((-0.375, -0.1125575))
                .extrude(0.165929)
                )

square_right = (cq.Workplane("XY")
                 .rect(0.126106, 0.225664)
                 .translate((0.375, -0.1125575))
                 .extrude(0.165929)
                 )

# Combine all the shapes
result = U_shape.union(square_left).union(square_right)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")