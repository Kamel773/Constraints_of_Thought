from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
              .rect(1.23418, 0.617188)
              .extrude(0.75)
              # Create two short cylinders
              .faces(">Z")
              .fillet(0.01)
              .workplane(offset=-0.75)
              .rect(0.380469, 0.380469)
              .extrude(0.140625)
              # Position the cylinders symmetrically at the bottom of the prism
              .workplane(offset=-0.75)
              .rect(0.380469 + 0.118359 + 0.380469, 0.617188)
              .extrude(0.140625)
              # Combine the cylinders with the rectangular prism
              .combine(
                  cq.Workplane("XY")
                  .rect(1.23418, 0.617188)
                  .extrude(0.75)
              )
              # Export the object to an STL file
              ).val().exportStl("CoT_RS.stl")