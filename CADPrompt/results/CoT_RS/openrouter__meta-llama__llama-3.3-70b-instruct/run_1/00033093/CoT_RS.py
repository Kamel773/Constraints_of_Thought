from cadquery import cq

# Create a rectangular plate
plate = cq.Workplane("XY").rect(1.16102, 0.0729).extrude(1.5)

# Cut out two small symmetric holes
result = (plate
          .faces("+Z").workplane()
          .center(0.252909 - 0.5 * 1.16102, 0.595655 - 0.5 * 1.5)
          .hole(0.072899 / 2)
          .center(0.127776 - 0.5 * 1.16102 + 1.16102, 0.595655 - 0.5 * 1.5)
          .hole(0.072899 / 2)
          )

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")