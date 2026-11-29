from cadquery import cq

# Create a new CadQuery assembly is not needed in this case

# Draw the U-shaped sketch
U_shape = (cq.Workplane("XY")
             .rect(0.75, 0.199115)
             .extrude(0.165929)
              )

# Create the two square sketches
square_left = (cq.Workplane("XY")
                .moveTo(0, 0.199115/2- 0.126106/2)
                .rect(0.126106, 0.225664)
                .extrude(0.165929)
                 )

square_right = (cq.Workplane("XY")
                 .moveTo(0.75 - 0.126106, 0.199115/2- 0.225664/2)
                 .rect(0.126106, 0.225664)
                 .extrude(0.165929)
                  )

# Combine the U-shape and the squares
result = U_shape.union(square_left).union(square_right)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")