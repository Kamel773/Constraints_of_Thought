from cadquery import cq

# Create a new CadQuery assembly
result = cq

# Create a U-shaped sketch
U_shape = (cq.Sketch()
             .rect(0.75, 0.3)
             .vertices()
             .fillet(0.05)
             )

# Fill in the empty space of the U-shape
filled_U_shape = U_shape.rect(0.75, 0.3).fillet(0.05)

# Close the open part of the U-shape with a rectangle
closed_U_shape = (filled_U_shape
                  .rect(0.75 + 0.45, 0.3)
                  .fillet(0.05)
                  )

# Extrude the sketch to form a 3D object with a height of 0.15 units for the base
base = (cq.Workplane("XY")
         .placeSketch(U_shape)
         .extrude(0.15)
         )

# Add additional elements extending up to 0.45 units
additional_elements = (cq.Workplane("XY")
                       .placeSketch(U_shape)
                       .extrude(0.45)
                       )

# Combine the base and additional elements
U_shaped_bracket = base.union(additional_elements)

# Save the output as an STL file
U_shaped_bracket.val().exportStl("CoT.stl")