from cadquery import cq

# Create a rectangular block
result = (cq.Workplane("XY")
            .rect(0.47368, 0.31579)
            .extrude(0.75)
            )

# Position a cylinder above the midpoint of the rectangle and negatively extrude it
result = (result
            .faces(">Z")
            .wire(cq.Workplane("XY")
                  .moveTo(0.47368/2 - 0.196206/2, 0.31579/2 - 0.196206/2)
                  .circle(0.196206/2)
                  )
            .cutThruAll()
            )

# Position the top of the cylinder 0.146132 units below the top surface of the rectangle
result = (result
            .translate((0, 0, -0.146132))
            )

# Create a thin slit extending from the top of the circular hole to the shorter edge of the rectangle
slit = (cq.Workplane("XY")
          .moveTo(0.47368/2, 0.31579/2)
          .lineTo(0.47368/2, 0)
          .lineTo(0.47368/2 + 0.007895/2, 0)
          .lineTo(0.47368/2 + 0.007895/2, 0.31579/2)
          .close()
          .extrude(-0.196132)
          )

# Subtract the slit from the result
result = (result
            .cut(slit)
            )

# Save the output as an STL file
result.val().exportStl("CoT.stl")