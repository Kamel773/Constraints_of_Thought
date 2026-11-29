from cadquery import cq

cq = cq

# Create a rectangular plate
plate = (cq.Workplane("XY")
             .rect(1.16102, 0.0729)
             .extrude(1.5))

# Cut out two small symmetric holes
result = (plate
          .faces("+Z")
          .workplane()
          .center(0.252909 - 1.16102/2, 0)
          .circle(0.072899/2)
          .cutThruAll()
          .faces("+Z")
          .workplane()
          .center(1.16102/2 - 0.127776, 0)
          .circle(0.072899/2)
          .cutThruAll())

# Save the result as an STL file
result.val().exportStl("ToT.stl")