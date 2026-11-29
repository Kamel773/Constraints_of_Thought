from cadquery import cq

# Create a new CadQuery assembly
L_shape = (cq.Workplane("XY")
              .rect(0.75, 0.75)
              .extrude(0.1875)
              .union(cq.Workplane("XY")
                       .rect(0.75, 0.1875)
                       .extrude(0.1875)
                       .translate((0, 0.5625, 0)))
              )

# Save the object as an STL file
L_shape.val().exportStl("CoT.stl")