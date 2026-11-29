from cadquery import cq

# Create a hollow cylinder
result = (cq.Workplane("XY")
          .circle(0.3513375)
          .extrude(0.75)
          .faces(">Z")
          .circle(0.3022275)
          .extrude(-0.75)
          .union(
               cq.Workplane("XY")
              .rect(0.702675, 0.702675)
              .extrude(0.75)
              .translate((0, 0, -0.75))
              .cut(
                   cq.Workplane("XY")
                  .rect(0.702675, 0.702675)
                  .center(0, 0)
                  .extrude(0.75)
               )
           )
       )

# Save the result as an STL file
result.val().exportStl("CoT.stl")