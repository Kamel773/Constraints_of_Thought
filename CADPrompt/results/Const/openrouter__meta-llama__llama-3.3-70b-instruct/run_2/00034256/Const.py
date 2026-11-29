from cadquery import cq

# Define the base dimensions
base_length = 0.75
base_width = 0.3
U_width = 0.3
base_height = 0.15
total_height = 0.45

# Create a U-shaped sketch
U_shape = (cq.Sketch()
              .rect(base_length, base_width)
              .vertices()
              .fillet(0.05)
              )

# Fill in the empty space of the U-shape while maintaining base dimensions
filled_U_shape = (cq.Sketch()
                  .rect(base_length, base_width)
                  .vertices()
                  .fillet(0.05)
                  )

# Close the open part of the U-shape with a wider rectangle
rectangle_width = U_width + 0.45
closing_rectangle = (cq.Sketch()
                     .rect(rectangle_width, base_width)
                     .vertices()
                     .fillet(0.05)
                     )

# Extrude the sketch to form a 3D object with specified base height
extruded_object = (cq.Workplane("XY")
                   .placeSketch(filled_U_shape)
                   .extrude(base_height)
                   )

# Add additional elements to extend the object up to the specified total height
additional_elements = (extruded_object
                       .faces("<Z")
                       .workplane(centerOption="CenterOfMass")
                       .rect(base_length, base_width)
                       .extrude(total_height - base_height)
                       )

# Save the output as an STL file
result = additional_elements.val()
result.exportStl("Const.stl")