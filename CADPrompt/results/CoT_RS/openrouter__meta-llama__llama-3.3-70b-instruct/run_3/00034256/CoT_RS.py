# Import the CadQuery library
from cadquery import cq

# Create a U-shaped sketch with a base length of 0.75 units and a width of 0.3 units
U_shape = (cq.Sketch()
              .rect(0.75, 0.3)
              .vertices()
              .fillet(0.05)
               )

# Fill in the empty space of the U-shape
U_shape_filled = (cq.Sketch()
                .rect(0.75, 0.3)
                .vertices()
                .fillet(0.05)
                 )

# Close the open part of the U-shape with a rectangle that is wider than the U's width by 0.45 units
U_shape_closed = (cq.Sketch()
                .rect(0.75, 0.3 + 0.45)
                .vertices()
                .fillet(0.05)
                 )

# Extrude this sketch to form a 3D object with a height of 0.15 units for the base and additional elements extending up to 0.45 units
result = (cq.Workplane("XY")
          .placeSketch(U_shape)
          .extrude(0.15)
          .faces("<Z")
          .workplane(
               offset=0.15,
               invert=False,
           )
          .placeSketch(U_shape_filled)
          .extrude(0.3)
           )

# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")