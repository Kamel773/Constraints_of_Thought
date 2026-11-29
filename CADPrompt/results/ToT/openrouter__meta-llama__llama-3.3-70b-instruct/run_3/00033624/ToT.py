from cadquery import cq

cq = cq
# Create a rectangle
result = (cq.Workplane("XY")
           .rect(0.21429, 0.75)
           .extrude(0.21429)
           # Create two cylindrical holes
           .faces("<Z")
           .fillet(0.01)
           .workplane(offset=0.107)
           .moveTo(0.048699 + 0.026855, 0.375)
           .circle(0.026855)
           .cutThruAll()
           .workplane(offset=0.107)
           .moveTo(0.15941 - 0.026855, 0.375)
           .circle(0.026855)
           .cutThruAll())

# Save the result to a file
result.val().exportStl("ToT.stl")