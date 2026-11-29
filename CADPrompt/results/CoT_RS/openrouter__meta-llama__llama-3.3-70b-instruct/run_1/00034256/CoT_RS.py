from cadquery import cq

# Create a U-shaped sketch
U_shape = (cq.Sketch()
             .rect(0.75, 0.3)
             .translate((-0.375, -0.15))
             )

# Add another rectangle to the U-shape
U_shape = U_shape.add(cq.Sketch().rect(0.3, 0.3).translate((0, -0.15)))

# Close the open part of the U-shape with a rectangle
U_shape_closed = U_shape.add(cq.Sketch().rect(0.75 + 0.45, 0.3).translate((-0.375 - 0.225, -0.15)))

# Extrude the sketch to form a 3D object
U_bracket = (cq.Workplane("XY")
              .placeSketch(U_shape_closed)
              .extrude(0.15)
              .faces("<Z")
              .workplane(offset=0.15)
              .placeSketch(U_shape)
              .extrude(0.3)
               )

# Save the output as an STL file
U_bracket.val().exportStl("CoT_RS.stl")