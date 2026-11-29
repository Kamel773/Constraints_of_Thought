from cadquery import cq

# Create a rectangular plate
result = (cq.Workplane("XY")
           .rect(1.16102, 0.0729)
           .extrude(1.5)
           # Cut out two small symmetric holes
           .faces("<Z")
           .fillet(0.01)
           .faces(">Z")
           .workplane()
           .center(0.252909 - 0.0729 / 2, 0)
           .circle(0.072899 / 2)
           .cutThruAll()
           .workplane()
           .center(1.16102 - 0.127776 - 0.0729 / 2, 0)
           .circle(0.072899 / 2)
           .cutThruAll())

# Save the result as an STL file
result.val().exportStl("ToT.stl")