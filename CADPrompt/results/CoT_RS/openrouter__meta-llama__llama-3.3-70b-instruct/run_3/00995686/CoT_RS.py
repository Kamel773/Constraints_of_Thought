from cadquery import cq

# Create a hollow cylinder
result = (cq.Workplane("XY")
          .circle(0.3513375)
          .extrude(0.75)
          .faces('>Z')
          .fillet(0.049281)
          .wires()
          .toPending()
          .extrude(-0.049281, combine=True)
           )

# Cut out a sector of the hollow cylinder by removing a box-shaped section
result = result.faces('>Z').fillet(0.049281).cut((cq.Workplane("XY")
                                                        .rect(0.702675, 0.75)
                                                        .extrude(0.75)  # Change here to match the height of the cylinder
                                                         ))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")