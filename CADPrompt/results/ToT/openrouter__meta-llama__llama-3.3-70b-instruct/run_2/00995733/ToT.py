from cadquery import cq

cq = cq
# Define the dimensions
horizontal_length = 0.024896
vertical_length = 0.752339
depth = 0.018672

cq = (cq.Workplane("XY")
       # Draw the horizontal section
       .moveTo(-horizontal_length/2, 0)
       .lineTo(horizontal_length/2, 0)
       # Draw the vertical section with a spline curve
       .spline([(horizontal_length/2, 0), (horizontal_length/2 + 0.1, 0.1), (horizontal_length/2 + 0.2, 0.2)])
       .lineTo(horizontal_length/2, vertical_length)
       # Close the sketch
       .close()
       # Extrude the sketch to create the 3D object
       .extrude(depth)
      )
# Save the output as an STL file
cq.val().exportStl("ToT.stl")