from cadquery import cq

# Create a U-shaped sketch on the X-Y plane
U_shape = (cq.Workplane("XY")
              .rect(0.75, 0.199115)
              .extrude(0.165929)
              )

# Create a square sketch for the bottom left corner
left_square = (cq.Workplane("XY")
                 .rect(0.126106, 0.225664)
                 .translate((-0.375, -0.0995575))  # Position at bottom left corner with overlap
                 .extrude(0.165929)
                 )

# Create a square sketch for the bottom right corner
right_square = (cq.Workplane("XY")
                  .rect(0.126106, 0.225664)
                  .translate((0.375, -0.0995575))  # Position at bottom right corner with overlap
                  .extrude(0.165929)
                  )

# Combine all extruded shapes into a single 3D object
result = U_shape.union(left_square).union(right_square)

# Export the result as an STL file
result.val().exportStl("Const.stl")