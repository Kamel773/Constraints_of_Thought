from cadquery import cq

# Create the first rectangle
result = (cq.Workplane("XY")
           .rect(1.40217, 0.062517)
           .extrude(0.75)
           )

# Create the second rectangle on top of the first one
result = (result
           .workplane(offset=0.75)
           .rect(1.27174, 0.103421)
           .extrude(0.75)
           .union(result)
           )

# Create the trapezoid on top of the second rectangle
trapezoid = (cq.Workplane("XY")
              .workplane(offset=1.5)
              .moveTo(0.5 * (1.33696 - 1.27174) / 2, 0)
              .lineTo(0.5 * (1.33696 - 1.27174) / 2 + 1.33696 / 2, 0.103421 / 2)
              .lineTo(0.5 * (1.33696 - 1.27174) / 2 + 1.33696 / 2 - (1.33696 - 1.21824) / 2, 0.75)
              .lineTo(0.5 * (1.33696 - 1.27174) / 2 - (1.33696 - 1.21824) / 2, 0.75)
              .close()
              .extrude(0.75)
              )

# Combine the three parts
result = result.union(trapezoid)

# Save the output as an STL file
result.val().exportStl("ToT.stl")