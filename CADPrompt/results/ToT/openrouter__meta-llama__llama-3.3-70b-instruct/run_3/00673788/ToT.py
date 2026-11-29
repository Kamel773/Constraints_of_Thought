from cadquery import cq

cq = cq
# Create a square with dimensions 1.5 by 1.5 units
result = (cq.Workplane("XY")
           .rect(1.5, 1.5)
           .extrude(0.09375)
           )
# Cut out a large right triangle from the bottom-right corner of the rectangle
result = (result
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .moveTo(1.5 - 1.125, 0)
           .lineTo(1.5, 0)
           .lineTo(1.5, 1.5 - 1.3125)
           .close()
           .cutThruAll()
           )
# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")